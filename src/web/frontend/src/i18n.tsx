import {
  createContext,
  type ReactNode,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import { api, definirLingua, ErroApi, type Lingua } from "./api";
import { Casca } from "./Casca";
import { INCORPORADO } from "./caminhos";
import { guardarPreferencia, lerPreferencia } from "./preferencias";
import { useTentarDeNovo } from "./rede";
import { definirLinguaDaRota, LINGUAS_COM_PREFIXO, linguaDoCaminho } from "./rota";

export type Params = Record<string, string | number>;

/** A língua para o `Intl`: «pt» sozinho é, para os browsers, o do Brasil («€ 1.500,00»); o do site é o de Portugal («1500,00 €»). */
export function localeDe(lingua: string): string {
  return lingua === "pt" ? "pt-PT" : lingua;
}

/**
 * Troca {parametros} pelos valores; o que não vier nos parâmetros fica como está. `{n:página|páginas}` escreve a primeira palavra quando `n` é 1
 * e a segunda nos outros casos (igual a `core/i18n.py`).
 */
export function traduzir(textos: Record<string, string>, chave: string, params?: Params): string {
  const texto = textos[chave];
  if (texto === undefined) return chave;
  if (!params) return texto;
  return texto.replace(
    /\{(\w+)(?::([^{}|]*)\|([^{}|]*))?\}/g,
    (inteiro, nome: string, singular?: string, plural?: string) => {
      if (!(nome in params)) return inteiro;
      if (singular === undefined) return String(params[nome]);
      return (String(params[nome]) === "1" ? singular : plural) ?? "";
    },
  );
}

interface Contexto {
  t: (chave: string, params?: Params) => string;
  /** A língua dos textos que já chegaram (muda só quando os textos novos estão prontos). */
  lingua: string;
  linguas: Lingua[];
  mudarLingua: (codigo: string) => void;
  /** Quantas vezes falhou mudar de língua (a interface fica na que estava). */
  falhasDaLingua: number;
}

/**
 * A língua ao abrir: a do URL, ou português. Só o endereço em que a app instalada abre (`/criar?app=1`, o `start_url` do manifesto, um só
 * para todas as línguas) segue a língua guardada: com rede já o servidor redireciona (`preferencias.py`); sem rede decide-se aqui.
 * O sorteio que se põe noutros sites tem um só endereço e traz a língua em `?lingua=`.
 */
function linguaInicial(): string {
  const { pathname, search } = window.location;
  if (pathname === INCORPORADO) {
    const pedida = new URLSearchParams(search).get("lingua") ?? "";
    return LINGUAS_COM_PREFIXO.includes(pedida) ? pedida : "pt";
  }
  const guardada = pathname === "/criar" && search === "?app=1" ? lerPreferencia("lingua") : null;
  const conhecida = guardada !== null && LINGUAS_COM_PREFIXO.includes(guardada);
  return linguaDoCaminho() ?? (conhecida ? guardada : "pt");
}

/** O nome de uma língua escrito nela própria, para quando a lista do servidor não chegou. */
function nomeDaLingua(codigo: string): string {
  try {
    return new Intl.DisplayNames([codigo], { type: "language" }).of(codigo) ?? codigo;
  } catch {
    return codigo;
  }
}

const I18n = createContext<Contexto | null>(null);

export function ProvedorI18n({ children }: { children: ReactNode }) {
  const [lista, setLista] = useState<Lingua[]>([]);
  const [linguasProntas, setLinguasProntas] = useState(false);
  const [listaFalhou, setListaFalhou] = useState(false);
  // a língua do URL (`/en/tutorial`) manda; sem prefixo é sempre português (`rota.tsx`): nunca a guardada nem a do
  // browser/servidor, senão um robô ou um browser sem Accept-Language em português acabava a ver a página em inglês
  // e o URL era reescrito sozinho (ver `docs/SEO.md`). `linguaDoCaminho()` lê uma lista fixa no próprio ficheiro
  // (`LINGUAS_COM_PREFIXO`, testada contra a do servidor), por isso decide-se já aqui, sem esperar por `/api/linguas`:
  // isso deixa pedir `/api/textos/<lingua>` em paralelo com `/api/linguas`, em vez de só a seguir a ela resolver
  // (antes era em série, ~0.6 s perdidos no LCP). A app só se mostra quando as duas tiverem respondido (abaixo,
  // `linguasProntas && carregados`): sem isso o cabeçalho chegou a montar-se com o seletor de línguas ainda vazio
  // (zero <option>), por um instante, sempre que `/api/textos` respondia primeiro — um teste de contraste apanhou-o.
  const [pedida, setPedida] = useState(() => ({ codigo: linguaInicial(), guardar: false }));
  const [carregados, setCarregados] = useState<{ lingua: string; textos: Record<string, string> } | null>(
    null,
  );
  /** A última falha a pedir textos quando ainda não há nenhuns para mostrar. */
  const [erro, setErro] = useState<unknown>(null);
  const [falhasDaLingua, setFalhasDaLingua] = useState(0);
  const haTextos = useRef(false);
  const [tentativaDaLista] = useTentarDeNovo(listaFalhou);
  const [tentativa, tentarJa] = useTentarDeNovo(erro !== null);
  // escolher uma língua no seletor também a guarda num cookie (só depois de os textos dela chegarem): só serve para, mais tarde, quem abrir
  // `/` (português) ir para a sua (o servidor redireciona; ver `preferencias.ts`). O português é o de `/`: escolhê-lo apaga o cookie em vez
  // de o guardar.
  const mudarLingua = useCallback((codigo: string) => setPedida({ codigo, guardar: true }), []);

  // a lista das línguas: se falhar, o site mostra-se na mesma (só com a língua atual no seletor) e a lista volta a pedir-se
  // biome-ignore lint/correctness/useExhaustiveDependencies: `tentativaDaLista` só serve para pedir de novo
  useEffect(() => {
    api
      .linguas()
      .then((l) => {
        setLista(l.linguas);
        setListaFalhou(false);
      })
      .catch(() => setListaFalhou(true))
      .finally(() => setLinguasProntas(true));
  }, [tentativaDaLista]);

  // biome-ignore lint/correctness/useExhaustiveDependencies: `tentativa` só serve para pedir de novo
  useEffect(() => {
    let atual = true;
    api
      .textos(pedida.codigo)
      .then((r) => {
        if (!atual) return;
        if (pedida.guardar) guardarPreferencia("lingua", r.lingua === "pt" ? null : r.lingua);
        definirLingua(r.lingua); // antes de os componentes pedirem à API na língua nova
        document.documentElement.lang = r.lingua.replace(
          /-([a-z]{2})$/,
          (_, regiao: string) => `-${regiao.toUpperCase()}`,
        ); // pt-br → pt-BR
        definirLinguaDaRota(r.lingua); // o URL passa a ter o prefixo desta língua
        haTextos.current = true;
        setErro(null);
        setCarregados({ lingua: r.lingua, textos: r.textos });
      })
      .catch((e: unknown) => {
        if (!atual) return;
        // com textos já à vista nunca se desmonta o site (perdia-se o que a pessoa escreveu): fica a língua que estava
        if (haTextos.current) setFalhasDaLingua((n) => n + 1);
        else setErro(e ?? "erro");
      });
    return () => {
      atual = false;
    };
  }, [pedida, tentativa]);

  const t = useCallback(
    (c: string, p?: Params) => traduzir(carregados?.textos ?? {}, c, p),
    [carregados], // o mesmo `t` enquanto a língua não muda
  );
  const valor = useMemo<Contexto | null>(() => {
    if (!carregados || !linguasProntas) return null;
    const { lingua } = carregados;
    const linguas = lista.length ? lista : [{ codigo: lingua, nome: nomeDaLingua(lingua) }];
    return { t, lingua, linguas, mudarLingua, falhasDaLingua };
  }, [t, carregados, linguasProntas, lista, mudarLingua, falhasDaLingua]);

  if (valor) return <I18n.Provider value={valor}>{children}</I18n.Provider>;
  if (erro === null) return <Casca />;
  // a 1.ª carga falhou: repete-se sozinha (`useTentarDeNovo`), mas ainda não há textos traduzidos — uma frase em português e inglês
  return (
    <Casca>
      <div className="pagina">
        <section className="cartao texto-pagina" role="alert" data-testid="sem-textos">
          {erro instanceof ErroApi ? (
            <p>{erro.message}</p>
          ) : (
            <>
              <p>Não foi possível falar com o servidor. Verifique a ligação.</p>
              <p lang="en">Could not reach the server. Check your connection.</p>
            </>
          )}
          <button type="button" onClick={tentarJa}>
            Tentar de novo / Try again
          </button>
        </section>
      </div>
    </Casca>
  );
}

export function useI18n(): Contexto {
  const c = useContext(I18n);
  if (!c) throw new Error("useI18n fora do ProvedorI18n");
  return c;
}
