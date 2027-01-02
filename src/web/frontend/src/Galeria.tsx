import { useEffect, useRef, useState } from "react";
import { api, type Campos } from "./api";
import {
  dataDeHoje,
  FORMATOS_DATA,
  type FormatoData,
  formatarData,
  MAX_DATA,
  textoDaData,
} from "./dataSorteio";
import { useDialogos } from "./dialogos";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";
import { SeletorData } from "./SeletorData";
import { SeletorDesenho } from "./SeletorDesenho";
import { useSessao } from "./sessao";

/** Os desenhos da galeria (`core/galeria.py`); os nomes são próprios e não se traduzem, como os dos temas. */
export const DESENHOS = [
  { id: "bosque", nome: "Bosque" },
  { id: "quermesse", nome: "Quermesse" },
  { id: "natal", nome: "Natal" },
  { id: "gala", nome: "Gala" },
  { id: "pascoa", nome: "Páscoa" },
  { id: "carnaval", nome: "Carnaval" },
  { id: "santos", nome: "Santos Populares" },
  { id: "coracao", nome: "Coração" },
  { id: "praia", nome: "Praia" },
  { id: "halloween", nome: "Halloween" },
  { id: "magusto", nome: "Magusto" },
  { id: "futebol", nome: "Futebol" },
  { id: "escola", nome: "Escola" },
  { id: "festival", nome: "Festival" },
  { id: "solidaria", nome: "Solidária" },
  { id: "bombeiros", nome: "Bombeiros" },
  { id: "retro", nome: "Retro" },
  { id: "minimal", nome: "Minimalista" },
  { id: "vindima", nome: "Vindima" },
  { id: "arraial", nome: "Arraial" },
  { id: "tesouro", nome: "Tesouro" },
  { id: "primavera", nome: "Primavera" },
  { id: "inverno", nome: "Inverno" },
  { id: "cinema", nome: "Cinema" },
  { id: "aniversario", nome: "Aniversário" },
] as const;

/** Os tamanhos do bilhete (`core/galeria.py`: `TAMANHOS`): quantos cabem numa folha A4, e a página do template em pt (para a imagem não saltar). */
export const TAMANHOS = [
  { id: "grande", porFolha: 5, rotulo: "5 (189 × 54 mm)", largura: 539, altura: 156 },
  { id: "medio", porFolha: 8, rotulo: "8 (98 × 70 mm)", largura: 283, altura: 203 },
  { id: "pequeno", porFolha: 10, rotulo: "10 (98 × 56 mm)", largura: 283, altura: 162 },
] as const;

/** Quantos números vai ter a rifa, ou 0 se ainda não se sabe ao certo (séries e números saltados: aí é o resumo do gerador que faz as contas). */
function quantosNumeros({ inicio, fim, prefixos, saltar, passo }: Campos): number {
  const [de, ate, cada] = [inicio, fim, passo.trim() || "1"].map((x) =>
    /^\d+$/.test(x.trim()) ? Number(x) : Number.NaN,
  ) as [number, number, number];
  return ate >= de && cada > 0 && !prefixos.trim() && !saltar.trim() ? Math.floor((ate - de) / cada) + 1 : 0;
}

/** Quantos prémios a pessoa pode escolher (`core/galeria.py`: `MIN_PREMIOS`, `MAX_PREMIOS`). */
export const MIN_PREMIOS = 3;
export const MAX_PREMIOS = 10;
const QUANTOS = Array.from({ length: MAX_PREMIOS - MIN_PREMIOS + 1 }, (_, i) => MIN_PREMIOS + i);

interface Textos {
  titulo: string;
  organizacao: string;
  premios: string[];
  data: string;
  preco: string;
  autorizacao: string;
}
const VAZIOS: Textos = {
  titulo: "",
  organizacao: "",
  premios: Array(MAX_PREMIOS).fill(""),
  data: "",
  preco: "",
  autorizacao: "",
};
/** Um valor com a moeda antes ou depois («2 €», «R$ 1,50»); «3 por 5 €» não é o preço de cada bilhete. */
const UM_PRECO = /^\D{0,5}\d[\d.,]*\D{0,5}$/;

/** Quantas letras cabem no preço e no n.º da autorização (`core/galeria.py`: `MAX_PRECO`, `MAX_AUTORIZACAO`). */
const MAX_PRECO = 20;
const MAX_AUTORIZACAO = 30;

/** O limite à vista no canto da caixa («12/50»): o `maxLength` corta em silêncio, por isso a pessoa vê quanto já escreveu e quanto cabe. */
function Contagem({ valor, max }: { valor: string; max: number }) {
  return (
    <span className="contagem" aria-hidden="true">
      {valor.length}/{max}
    </span>
  );
}

/**
 * «Não tem modelo? Escolha um desenho pronto»: um desenho, os textos da rifa, e «Usar este template» cria o template e os algarismos na sessão.
 * A pré-visualização desenha-se no servidor (com os textos escritos); as letras que a Vera não tem dão um aviso em vez de uma imagem.
 */
export function Galeria({
  desativado,
  campos,
  mudarPreco,
  aoAlternar,
  pedido = "",
}: {
  desativado: boolean;
  campos: Campos;
  /** O preço escrito no bilhete serve também para a conta de quanto se angaria, em «Números» (se lá não houver já um). */
  mudarPreco?: (preco: string) => void;
  /** Abriu-se ou fechou-se a caixa. */
  aoAlternar?: (aberta: boolean) => void;
  /** O desenho que a pessoa escolheu noutra página (`/criar?galeria=natal`): a caixa abre-se com ele, à vista. Um que não existe ignora-se. */
  pedido?: string;
}) {
  const { t, lingua } = useI18n();
  const s = useSessao();
  const { confirmar } = useDialogos();
  const [aberto, setAberto] = useState(false);
  const [desenho, setDesenho] = useState<string>(DESENHOS[0].id);
  const [idTamanho, setIdTamanho] = useState<string>(TAMANHOS[0].id);
  const tamanho = TAMANHOS.find((x) => x.id === idTamanho) ?? TAMANHOS[0];
  const numeros = quantosNumeros(campos);
  // como `pedido.resumo_do_pedido`: com «vários PDFs», cada ficheiro começa numa folha nova (#570)
  const maximo =
    campos.modo === "varios" && /^\d+$/.test(campos.max_ficheiro.trim()) ? Number(campos.max_ficheiro) : 0;
  const ficheiros = maximo > 0 ? Math.ceil(numeros / maximo) : 1;
  const porFicheiro = maximo > 0 ? maximo : numeros;
  const paginas =
    ficheiros > 0
      ? (ficheiros - 1) * Math.ceil(porFicheiro / tamanho.porFolha) +
        Math.ceil((numeros - (ficheiros - 1) * porFicheiro) / tamanho.porFolha)
      : 0;
  const [f, setF] = useState<Textos>(VAZIOS);
  const [quantos, setQuantos] = useState(MIN_PREMIOS);
  const [diaIso, setDiaIso] = useState(""); // a data escolhida no calendário (aaaa-mm-dd)
  const [formato, setFormato] = useState<FormatoData>("longo");
  const [antes, setAntes] = useState("");
  const [prev, setPrev] = useState<Textos>(VAZIOS);
  const [imagem, setImagem] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const anterior = useRef("");
  const caixa = useRef<HTMLDetailsElement>(null);

  useEffect(() => {
    const el = caixa.current;
    if (!el || !DESENHOS.some((d) => d.id === pedido)) return;
    setDesenho(pedido);
    el.open = true;
    el.querySelector("summary")?.focus({ preventScroll: true });
    el.scrollIntoView({ block: "start", behavior: "instant" }); // a página acabou de abrir: aparece já ali, não desliza
  }, [pedido]);

  // só contam os prémios das caixas que se vêem (os das caixas escondidas ficam guardados, mas não vão na rifa)
  const premios = f.premios.slice(0, quantos).filter((p) => p.trim());
  const chavePremios = JSON.stringify(premios);

  // a data que vai na rifa: a do calendário no formato escolhido, ou o texto escrito à mão
  const data = textoDaData({ iso: diaIso, formato, antes, livre: f.data, lingua: lingua });
  // sem nada escrito a rifa sai com os textos de exemplo (`Textos.ou_exemplo` em `core/galeria.py`)
  const vazio = !(
    f.titulo.trim() ||
    f.organizacao.trim() ||
    premios.length ||
    data ||
    f.preco.trim() ||
    f.autorizacao.trim()
  );
  const exemplo = diaIso || dataDeHoje(); // os formatos mostram-se com a data escolhida (ou a de hoje)

  // os textos só vão ao servidor depois de uma pequena espera (não a cada tecla)
  // biome-ignore lint/correctness/useExhaustiveDependencies: `chavePremios` já resume os prémios que contam
  useEffect(() => {
    const espera = setTimeout(() => setPrev({ ...f, premios, data }), 400);
    return () => clearTimeout(espera);
  }, [f.titulo, f.organizacao, f.preco, f.autorizacao, data, chavePremios]);

  // a pré-visualização só se pede com a galeria aberta
  // biome-ignore lint/correctness/useExhaustiveDependencies: `tentativa` só serve para pedir de novo quando a ligação volta
  useEffect(() => {
    if (!aberto) return;
    const controlo = new AbortController();
    api
      .galeriaPrevia(
        {
          desenho,
          t: prev.titulo,
          o: prev.organizacao,
          p: prev.premios,
          d: prev.data,
          v: prev.preco,
          a: prev.autorizacao,
          tamanho: idTamanho,
        },
        controlo.signal,
      )
      .then((blob) => {
        const url = URL.createObjectURL(blob);
        if (anterior.current) URL.revokeObjectURL(anterior.current);
        anterior.current = url;
        setImagem(url);
        setErro("");
      })
      .catch((e: unknown) => {
        if (e instanceof DOMException && e.name === "AbortError") return;
        setErro(textoDoErro(e, t));
        setPassageira(!erroDeConteudo(e));
      });
    return () => controlo.abort();
  }, [aberto, desenho, idTamanho, prev, t, tentativa]);

  useEffect(
    () => () => {
      if (anterior.current) URL.revokeObjectURL(anterior.current);
    },
    [],
  );

  const mudar = (campo: "titulo" | "organizacao" | "data" | "preco" | "autorizacao", valor: string) =>
    setF((x) => ({ ...x, [campo]: valor }));
  const mudarPremio = (i: number, valor: string) =>
    setF((x) => ({ ...x, premios: x.premios.map((p, j) => (j === i ? valor : p)) }));
  const usar = async () => {
    if (vazio && !(await confirmar(t("web_galeria_exemplo_aviso"), t("web_galeria_exemplo_usar")))) return;
    await s.usarGaleria({
      desenho,
      titulo: f.titulo,
      organizacao: f.organizacao,
      premios,
      data,
      preco: f.preco,
      autorizacao: f.autorizacao,
      tamanho: idTamanho,
    });
    const preco = f.preco.trim();
    if (UM_PRECO.test(preco) && !campos.preco.trim()) mudarPreco?.(preco);
  };
  const nomeDoDesenho = DESENHOS.find((d) => d.id === desenho)?.nome ?? "";

  return (
    <details
      ref={caixa}
      className="galeria"
      data-testid="galeria"
      onToggle={(e) => {
        setAberto(e.currentTarget.open);
        aoAlternar?.(e.currentTarget.open);
      }}
    >
      <summary>
        <Icone nome="paleta" />
        {t("web_galeria")}
      </summary>
      <SeletorDesenho
        opcoes={DESENHOS}
        valor={desenho}
        aoEscolher={setDesenho}
        nomeDaLista={t("web_galeria")}
      />
      <label>
        {t("web_galeria_tamanho")}
        <select
          value={idTamanho}
          onChange={(e) => setIdTamanho(e.target.value)}
          data-testid="galeria-tamanho"
        >
          {TAMANHOS.map((x) => (
            <option key={x.id} value={x.id}>
              {x.rotulo}
            </option>
          ))}
        </select>
      </label>
      {numeros > 0 && (
        <p className="suave" aria-live="polite" data-testid="galeria-folhas">
          {t(ficheiros > 1 ? "resumo_varios_papel" : "resumo_unico_papel", {
            qtd: numeros,
            ficheiros,
            paginas,
            papel: "A4",
          })}
        </p>
      )}
      {erro ? (
        <p role="alert" className="cor-aviso" data-testid="galeria-erro">
          {erro}
        </p>
      ) : (
        imagem && (
          <img
            className={`galeria-previa${tamanho.id === "grande" ? "" : " estreita"}`}
            src={imagem}
            alt={nomeDoDesenho}
            data-testid="galeria-previa"
            width={tamanho.largura}
            height={tamanho.altura}
          />
        )
      )}
      {vazio && imagem && !erro && (
        <p className="suave" data-testid="galeria-exemplo-nota">
          {t("web_galeria_exemplo_nota")}
        </p>
      )}
      <div className="linha">
        <label>
          {t("web_galeria_titulo")}
          <span className="campo-contado">
            <input
              value={f.titulo}
              maxLength={40}
              onChange={(e) => mudar("titulo", e.target.value)}
              data-testid="galeria-titulo"
            />
            <Contagem valor={f.titulo} max={40} />
          </span>
        </label>
        <label>
          {t("web_galeria_organizacao")}
          <span className="campo-contado">
            <input
              value={f.organizacao}
              maxLength={60}
              onChange={(e) => mudar("organizacao", e.target.value)}
              autoComplete="organization"
            />
            <Contagem valor={f.organizacao} max={60} />
          </span>
        </label>
      </div>
      <fieldset className="premios">
        <legend>{t("web_galeria_premios")}</legend>
        <label className="quantos-premios">
          {t("web_galeria_n_premios")}
          <select
            value={quantos}
            onChange={(e) => setQuantos(Number(e.target.value))}
            data-testid="galeria-n-premios"
          >
            {QUANTOS.map((n) => (
              <option key={n} value={n}>
                {n}
              </option>
            ))}
          </select>
        </label>
        {f.premios.slice(0, quantos).map((valor, i) => (
          // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
          <div className="premio-linha" key={i}>
            <span className="premio-n" aria-hidden="true">
              {i + 1}
            </span>
            <span className="campo-contado">
              <input
                value={valor}
                maxLength={50}
                onChange={(e) => mudarPremio(i, e.target.value)}
                aria-label={`${t("web_galeria_premios")} ${i + 1}`}
                data-testid={`galeria-premio-${i + 1}`}
              />
              <Contagem valor={valor} max={50} />
            </span>
          </div>
        ))}
      </fieldset>
      <fieldset className="data-sorteio">
        <legend>{t("web_galeria_data")}</legend>
        <div className="linha">
          {formato !== "livre" && (
            <SeletorData
              valor={diaIso}
              aoMudar={setDiaIso}
              rotulo={t("web_galeria_data")}
              testid="galeria-data"
            />
          )}
          <label>
            <span className="so-leitores">{t("web_galeria_data_formato")}</span>
            <select
              value={formato}
              onChange={(e) => setFormato(e.target.value as FormatoData)}
              aria-label={t("web_galeria_data_formato")}
              data-testid="galeria-data-formato"
            >
              {FORMATOS_DATA.map((fm) => (
                <option key={fm} value={fm}>
                  {formatarData(exemplo, fm, lingua)}
                </option>
              ))}
              <option value="livre">{t("web_galeria_data_livre")}</option>
            </select>
          </label>
        </div>
        {formato === "livre" ? (
          <span className="campo-contado">
            <input
              value={f.data}
              maxLength={MAX_DATA}
              onChange={(e) => mudar("data", e.target.value)}
              aria-label={t("web_galeria_data")}
              data-testid="galeria-data-livre"
            />
            <Contagem valor={f.data} max={MAX_DATA} />
          </span>
        ) : (
          <label>
            {t("web_galeria_data_antes")}
            <span className="campo-contado">
              <input
                value={antes}
                maxLength={20}
                onChange={(e) => setAntes(e.target.value)}
                data-testid="galeria-data-antes"
              />
              <Contagem valor={antes} max={20} />
            </span>
          </label>
        )}
      </fieldset>
      <label>
        {t("web_calc_preco_bilhete")}
        <span className="campo-contado">
          <input
            value={f.preco}
            maxLength={MAX_PRECO}
            onChange={(e) => mudar("preco", e.target.value)}
            data-testid="galeria-preco"
          />
          <Contagem valor={f.preco} max={MAX_PRECO} />
        </span>
      </label>
      <label>
        {t("web_galeria_autorizacao")}
        <span className="campo-contado">
          <input
            value={f.autorizacao}
            maxLength={MAX_AUTORIZACAO}
            onChange={(e) => mudar("autorizacao", e.target.value)}
            aria-describedby="galeria-autorizacao-dica"
            data-testid="galeria-autorizacao"
          />
          <Contagem valor={f.autorizacao} max={MAX_AUTORIZACAO} />
        </span>
      </label>
      <p className="suave" id="galeria-autorizacao-dica">
        {t("web_galeria_autorizacao_dica")}
      </p>
      <button
        type="button"
        disabled={desativado || !!erro}
        onClick={() => void usar()}
        data-testid="galeria-usar"
      >
        {t("web_galeria_usar")}
      </button>
    </details>
  );
}
