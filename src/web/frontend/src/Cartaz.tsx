import { useEffect, useRef, useState } from "react";
import { desvios } from "./agenda";
import { api, type CartazCatalogo, type ItemProgramaCartaz, type PedidoCartaz } from "./api";
import { CoresELogo } from "./CoresELogo";
import { guardarBlob, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { removerSemPerderFoco } from "./focoAoRemover";
import { FUNDO_LADO, MAX_ORIGINAL_MB, prepararFoto } from "./foto";
import { useI18n } from "./i18n";
import { Back, LigacaoParaRifas } from "./paginas";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";
import { SeletorData } from "./SeletorData";

const CHAVE = "rifas.cartaz"; // o rascunho fica só neste browser (nunca no servidor)
/** A última ligação partilhada do preçário (`Precario.tsx`): o atalho «usar a ligação do meu preçário» lê-a daqui. */
export const CHAVE_LIGACAO_PRECARIO = "rifas.ultima_ligacao_precario";
const ATRASO_MS = 400;

/** Os mesmos limites de omissão de `core/cartaz.py` (o catálogo do servidor traz os verdadeiros). */
const LIMITES_OMISSAO = {
  titulo: 60,
  subtitulo: 80,
  data_hora: 80,
  local: 80,
  linha: 60,
  linhas: 4,
  hora: 12,
  atividade: 60,
  programa: 8,
  legenda_link: 40,
  link: 300,
};

function inicial(): PedidoCartaz {
  return {
    titulo: "",
    subtitulo: "",
    data_hora: "",
    local: "",
    programa: [],
    linhas: [],
    desenho: "quermesse",
    formato: "A4",
    cores: ["", "", ""],
    logotipo: "",
    logo_lugar: "cabecalho",
    link: "",
    link_legenda: "",
    data: "",
    hora_inicio: "",
    hora_fim: "",
  };
}

function rascunhoValido(g: unknown): g is PedidoCartaz {
  if (!g || typeof g !== "object") return false;
  const p = g as Record<string, unknown>;
  return (
    typeof p.titulo === "string" &&
    typeof p.desenho === "string" &&
    typeof p.formato === "string" &&
    Array.isArray(p.programa) &&
    Array.isArray(p.linhas) &&
    Array.isArray(p.cores)
  );
}

/** Nada escrito em campo nenhum (linhas vazias não contam): o servidor desenha a festa de exemplo (`Cartaz.ou_exemplo` em `core/cartaz.py`). */
function semTexto(p: PedidoCartaz): boolean {
  const escritos = [p.titulo, p.subtitulo, p.data_hora, p.local, ...p.linhas];
  return ![...escritos, ...p.programa.flatMap((i) => [i.hora, i.atividade])].some((x) => x.trim());
}

/**
 * O cartaz da festa (`/cartaz`, bloco B10): o anúncio de uma só página (título, subtítulo, data/hora, local, programa estruturado, linhas livres),
 * com o aspeto de um dos desenhos do preçário e um QR opcional para qualquer ligação https:// (com um atalho para a do preçário partilhado mais
 * recente, se houver). A composição do próprio cartaz é diferente do preçário/calendário (fundo cheio, sem cartão): só se desenha no servidor
 * (`core/cartaz.py`), nunca aqui. A pré-visualização é a página inteira desenhada pelo servidor; nada se guarda.
 */
export function Cartaz() {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const [cat, setCat] = useState<CartazCatalogo | null>(null);
  const [p, setP] = useState<PedidoCartaz>(() => {
    try {
      const g: unknown = JSON.parse(localStorage.getItem(CHAVE) ?? "null");
      if (rascunhoValido(g)) return { ...inicial(), ...g, logotipo: "" };
    } catch {
      /* sem armazenamento ou rascunho estragado */
    }
    return inicial();
  });
  const [logo, setLogo] = useState(""); // fora do rascunho, como no preçário
  const [fundo, setFundo] = useState(""); // a imagem de fundo própria: também fora do rascunho, nunca se guarda
  const [ligacaoPrecario, setLigacaoPrecario] = useState("");
  const [previa, setPrevia] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const [aDesenhar, setADesenhar] = useState(false);
  const contador = useRef(0);
  const [faltaAgenda, setFaltaAgenda] = useState(""); // o que falta para o ficheiro da agenda (a chave do aviso)
  const campoData = useRef<HTMLDivElement>(null);
  const campoInicio = useRef<HTMLInputElement>(null);
  const ficheiroFundo = useRef<HTMLInputElement>(null);
  const chave = JSON.stringify(p);
  const vazio = semTexto(p);
  const faltaTitulo = !vazio && !p.titulo.trim(); // pede-se junto ao campo, sem ir ao servidor

  useEffect(() => {
    try {
      setLigacaoPrecario(localStorage.getItem(CHAVE_LIGACAO_PRECARIO) ?? "");
    } catch {
      /* sem armazenamento */
    }
  }, []);

  // os desenhos (e os formatos) são os do preçário: o catálogo traz os nomes na língua do site
  // biome-ignore lint/correctness/useExhaustiveDependencies: o catálogo pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    api
      .cartazCatalogo()
      .then((c) => ativo && setCat(c))
      .catch(() => undefined); // sem catálogo só não se escolhe o desenho (fica o de omissão)
    return () => {
      ativo = false;
    };
  }, [lingua, tentativa]);

  // biome-ignore lint/correctness/useExhaustiveDependencies: `chave` resume o pedido inteiro (sem o logótipo nem o fundo, que não ficam no rascunho)
  useEffect(() => {
    try {
      localStorage.setItem(CHAVE, chave);
    } catch {
      /* sem armazenamento */
    }
    if (faltaTitulo) {
      contador.current++; // uma resposta que ainda venha a caminho já não conta
      setErro("");
      setADesenhar(false);
      return;
    }
    const ctl = new AbortController();
    const eu = ++contador.current;
    setADesenhar(true);
    const espera = setTimeout(() => {
      api
        .cartazPrevia({ ...p, logotipo: logo, fundo }, ctl.signal)
        .then((b) => {
          if (eu !== contador.current) return;
          setPrevia((antes) => {
            if (antes) URL.revokeObjectURL(antes);
            return URL.createObjectURL(b);
          });
          setErro("");
          setADesenhar(false);
        })
        .catch((x: unknown) => {
          if (x instanceof DOMException && x.name === "AbortError") return;
          if (eu !== contador.current) return;
          setErro(textoDoErro(x, t));
          setPassageira(!erroDeConteudo(x));
          setADesenhar(false);
        });
    }, ATRASO_MS);
    return () => {
      clearTimeout(espera);
      ctl.abort();
    };
  }, [chave, logo, fundo, lingua, tentativa]);

  const mudar = (m: Partial<PedidoCartaz>) => {
    setFaltaAgenda("");
    setP((x) => ({ ...x, ...m }));
  };
  const mudarItem = (i: number, m: Partial<ItemProgramaCartaz>) =>
    setP((x) => ({ ...x, programa: x.programa.map((item, k) => (k === i ? { ...item, ...m } : item)) }));
  const mudarLinha = (i: number, v: string) =>
    setP((x) => ({ ...x, linhas: x.linhas.map((l, k) => (k === i ? v : l)) }));

  const descarregar = async (fazer: (p: PedidoCartaz) => Promise<Blob>, nome: string, ficheiro: string) => {
    // com tudo por escrever sai a festa de exemplo: só com a pessoa avisada
    if (vazio && !(await confirmar(t("web_cartaz_exemplo_aviso"), t("web_galeria_exemplo_usar")))) return;
    await correr(nome, async () => {
      try {
        guardarBlob(await fazer({ ...p, logotipo: logo, fundo }), ficheiro);
      } catch (x) {
        aviso(textoDoErro(x, t));
      }
    });
  };

  // sem título, dia ou (havendo hora de fim) hora de início não há evento: diz-se o que falta e leva-se a pessoa ao campo
  const agendar = async () => {
    const data = p.data ?? "";
    const inicio = p.hora_inicio ?? "";
    const falta = !p.titulo.trim()
      ? "err_cartaz_titulo"
      : !data
        ? "err_agenda_data"
        : p.hora_fim && !inicio
          ? "err_agenda_hora"
          : "";
    setFaltaAgenda(falta);
    if (falta) {
      if (falta === "err_agenda_data") campoData.current?.querySelector("button")?.focus();
      else if (falta === "err_agenda_hora") campoInicio.current?.focus();
      return;
    }
    await correr("cartaz.ics", async () => {
      try {
        const pedido = { ...p, ...desvios(data, inicio, p.hora_fim ?? "") }; // sem as imagens: a agenda não as leva
        guardarBlob(await api.cartazAgenda(pedido), `${t("web_fich_cartaz")}.ics`);
      } catch (x) {
        aviso(textoDoErro(x, t));
      }
    });
  };

  const recomecar = async () => {
    const mexido = chave !== JSON.stringify(inicial()) || !!logo || !!fundo;
    if (mexido && !(await confirmar(t("web_confirmar_apagar"), t("web_precario_recomecar")))) return;
    setP(inicial()); // o rascunho guardado segue-o
    setFaltaAgenda("");
    setLogo("");
    setFundo("");
  };

  const escolherFundo = async (f: File | undefined) => {
    if (!f) return;
    try {
      setFundo(await prepararFoto(f, FUNDO_LADO));
    } catch {
      aviso(t("err_cartaz_fundo", { mb: MAX_ORIGINAL_MB }));
    }
  };

  const limites = cat?.limites ?? LIMITES_OMISSAO;
  const desenhos = cat?.desenhos ?? [];
  const formatos = cat?.formatos ?? ["A4", "A3", "A2"];
  const padroes = desenhos.find((d) => d.id === p.desenho)?.cores ?? ["", "", ""];

  return (
    <div className="pagina precario cartaz">
      <article className="cartao texto-pagina" data-testid="cartaz">
        <h1>{t("web_cartaz_h1")}</h1>
        <p className="texto-longo">{t("web_cartaz_intro")}</p>
        <p>
          <Back /> <LigacaoParaRifas />
        </p>
      </article>
      <div className="precario-grelha">
        <div className="precario-editor">
          <section className="cartao texto-pagina">
            <h2>{t("web_cartaz_titulo")}</h2>
            <label>
              {t("web_precario_campo_titulo")}
              <input
                data-testid="cartaz-titulo"
                maxLength={limites.titulo}
                value={p.titulo}
                aria-invalid={faltaTitulo}
                aria-describedby={faltaTitulo ? "cartaz-falta-titulo" : undefined}
                onChange={(ev) => mudar({ titulo: ev.target.value })}
              />
            </label>
            {faltaTitulo && (
              <p id="cartaz-falta-titulo" className="cor-aviso" data-testid="cartaz-falta-titulo">
                {t("err_cartaz_titulo")}
              </p>
            )}
            <label>
              {t("web_cartaz_subtitulo")}
              <input
                data-testid="cartaz-subtitulo"
                maxLength={limites.subtitulo}
                value={p.subtitulo}
                onChange={(ev) => mudar({ subtitulo: ev.target.value })}
              />
            </label>
            <label>
              {t("web_cartaz_data_hora")}
              <input
                data-testid="cartaz-data-hora"
                maxLength={limites.data_hora}
                value={p.data_hora}
                onChange={(ev) => mudar({ data_hora: ev.target.value })}
              />
            </label>
            <label>
              {t("web_cartaz_local")}
              <input
                data-testid="cartaz-local"
                maxLength={limites.local}
                value={p.local}
                onChange={(ev) => mudar({ local: ev.target.value })}
              />
            </label>
          </section>

          <section className="cartao texto-pagina cartaz-agenda">
            <h2>{t("web_agenda_titulo")}</h2>
            <p className="suave" id="cartaz-agenda-dica">
              {t("web_agenda_dica")}
            </p>
            {/* o calendário do site (na língua escolhida), não o do browser */}
            <div className="cartaz-dia" ref={campoData}>
              <span>{t("web_agenda_data")}</span>
              <SeletorData
                testid="cartaz-data"
                rotulo={t("web_agenda_data")}
                valor={p.data ?? ""}
                aoMudar={(data) => mudar({ data })}
              />
            </div>
            <label>
              {t("web_agenda_inicio")}
              <input
                ref={campoInicio}
                type="time"
                data-testid="cartaz-hora-inicio"
                value={p.hora_inicio ?? ""}
                onChange={(ev) => mudar({ hora_inicio: ev.target.value })}
              />
            </label>
            <label>
              {t("web_agenda_fim")}
              <input
                type="time"
                data-testid="cartaz-hora-fim"
                value={p.hora_fim ?? ""}
                onChange={(ev) => mudar({ hora_fim: ev.target.value })}
              />
            </label>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_cartaz_programa")}</h2>
            <ol className="calendario-lista">
              {p.programa.map((item, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: as linhas do programa não têm identificador próprio
                <li key={i} className="calendario-linha" data-testid={`cartaz-programa-${i}`}>
                  <label>
                    {t("web_cartaz_hora")}
                    <input
                      data-testid={`cartaz-programa-${i}-hora`}
                      maxLength={limites.hora}
                      placeholder={t("web_cartaz_hora_ex")}
                      value={item.hora}
                      onChange={(ev) => mudarItem(i, { hora: ev.target.value })}
                    />
                  </label>
                  <label>
                    {t("web_calendario_atividade")}
                    <input
                      data-testid={`cartaz-programa-${i}-atividade`}
                      maxLength={limites.atividade}
                      value={item.atividade}
                      onChange={(ev) => mudarItem(i, { atividade: ev.target.value })}
                    />
                  </label>
                  <button
                    type="button"
                    className="botao secundario"
                    data-testid={`cartaz-programa-${i}-remover`}
                    onClick={(ev) =>
                      removerSemPerderFoco(
                        ev,
                        () => setP((x) => ({ ...x, programa: x.programa.filter((_, k) => k !== i) })),
                        '[data-testid^="cartaz-programa-"][data-testid$="-remover"]',
                        i,
                        '[data-testid="cartaz-mais-item"]',
                      )
                    }
                  >
                    {t("web_calendario_remover")}
                  </button>
                </li>
              ))}
            </ol>
            <button
              type="button"
              className="botao secundario"
              data-testid="cartaz-mais-item"
              disabled={p.programa.length >= limites.programa}
              onClick={() => setP((x) => ({ ...x, programa: [...x.programa, { hora: "", atividade: "" }] }))}
            >
              {t("web_cartaz_mais_item")}
            </button>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_cartaz_linhas_livres")}</h2>
            <ol className="calendario-lista">
              {p.linhas.map((linha, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: as linhas livres não têm identificador próprio
                <li key={i} className="calendario-linha" data-testid={`cartaz-linha-${i}`}>
                  <input
                    data-testid={`cartaz-linha-${i}-texto`}
                    aria-label={`${t("web_cartaz_linhas_livres")} ${i + 1}`}
                    maxLength={limites.linha}
                    value={linha}
                    onChange={(ev) => mudarLinha(i, ev.target.value)}
                  />
                  <button
                    type="button"
                    className="botao secundario"
                    data-testid={`cartaz-linha-${i}-remover`}
                    onClick={(ev) =>
                      removerSemPerderFoco(
                        ev,
                        () => setP((x) => ({ ...x, linhas: x.linhas.filter((_, k) => k !== i) })),
                        '[data-testid^="cartaz-linha-"][data-testid$="-remover"]',
                        i,
                        '[data-testid="cartaz-mais-linha"]',
                      )
                    }
                  >
                    {t("web_calendario_remover")}
                  </button>
                </li>
              ))}
            </ol>
            <button
              type="button"
              className="botao secundario"
              data-testid="cartaz-mais-linha"
              disabled={p.linhas.length >= limites.linhas}
              onClick={() => setP((x) => ({ ...x, linhas: [...x.linhas, ""] }))}
            >
              {t("web_cartaz_mais_linha")}
            </button>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_precario_aspeto")}</h2>
            {desenhos.length > 0 && (
              <label>
                {t("web_precario_aspeto")}
                <select
                  data-testid="cartaz-desenho"
                  value={p.desenho}
                  onChange={(ev) => mudar({ desenho: ev.target.value, cores: ["", "", ""] })}
                >
                  {desenhos.map((d) => (
                    <option key={d.id} value={d.id}>
                      {d.nome}
                    </option>
                  ))}
                </select>
              </label>
            )}
            <label>
              {t("web_precario_formato")}
              <select
                data-testid="cartaz-formato"
                value={p.formato}
                onChange={(ev) => mudar({ formato: ev.target.value })}
              >
                {formatos.map((f) => (
                  <option key={f} value={f}>
                    {f}
                  </option>
                ))}
              </select>
            </label>
            <CoresELogo
              cores={p.cores}
              padroes={padroes}
              logo={logo}
              lugar={p.logo_lugar ?? "cabecalho"}
              lugares={cat?.logo_lugares ?? ["cabecalho", "rodape"]}
              aoMudarCores={(cores) => mudar({ cores })}
              aoMudarLogo={setLogo}
              aoMudarLugar={(logo_lugar) => mudar({ logo_lugar })}
            />
            <h3 className="precario-sub">{t("web_cartaz_fundo")}</h3>
            <div className="precario-logo">
              {fundo ? (
                <>
                  <img
                    src={fundo}
                    alt=""
                    className="precario-logo-mini"
                    data-testid="cartaz-fundo-mini"
                    width={96}
                    height={56}
                  />
                  <button
                    type="button"
                    className="botao secundario"
                    data-testid="cartaz-fundo-tirar"
                    onClick={() => setFundo("")}
                  >
                    {t("web_cartaz_fundo_tirar")}
                  </button>
                </>
              ) : (
                <>
                  <button
                    type="button"
                    className="botao secundario"
                    onClick={() => ficheiroFundo.current?.click()}
                  >
                    {t("web_cartaz_fundo_escolher")}
                  </button>
                  <input
                    ref={ficheiroFundo}
                    type="file"
                    accept="image/png,image/jpeg"
                    hidden
                    data-testid="cartaz-fundo"
                    aria-label={t("web_cartaz_fundo_escolher")}
                    onChange={(ev) => {
                      void escolherFundo(ev.target.files?.[0]);
                      ev.target.value = "";
                    }}
                  />
                </>
              )}
            </div>
            <p className="suave">{t("web_cartaz_fundo_dica")}</p>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_cartaz_link")}</h2>
            <label>
              {t("web_cartaz_link")}
              <input
                data-testid="cartaz-link"
                type="url"
                maxLength={limites.link}
                placeholder="https://"
                value={p.link}
                onChange={(ev) => mudar({ link: ev.target.value })}
              />
            </label>
            {ligacaoPrecario && (
              <button
                type="button"
                className="botao secundario"
                data-testid="cartaz-usar-precario"
                onClick={() => mudar({ link: ligacaoPrecario })}
              >
                {t("web_cartaz_usar_precario")}
              </button>
            )}
            {p.link.trim() && (
              <label>
                {t("web_cartaz_link_legenda")}
                <input
                  data-testid="cartaz-link-legenda"
                  maxLength={limites.legenda_link}
                  value={p.link_legenda}
                  onChange={(ev) => mudar({ link_legenda: ev.target.value })}
                />
              </label>
            )}
          </section>
        </div>

        <aside className="precario-previa cartao texto-pagina" aria-live="polite">
          <h2>{t("web_cartaz_previa")}</h2>
          {previa ? (
            <img
              className={`precario-imagem${aDesenhar ? " a-desenhar" : ""}`}
              src={previa}
              alt={t("web_cartaz_previa")}
              data-testid="cartaz-previa"
              width={595}
              height={842}
            />
          ) : (
            !erro && !faltaTitulo && <p aria-busy="true">{t("web_precario_a_desenhar")}</p>
          )}
          {vazio && previa && !erro && (
            <p className="suave" data-testid="cartaz-exemplo-nota">
              {t("web_cartaz_exemplo_nota")}
            </p>
          )}
          {(erro || faltaTitulo) && (
            <p role="alert" data-testid="cartaz-erro">
              {faltaTitulo ? t("err_cartaz_titulo") : erro}
            </p>
          )}
          {faltaAgenda && (
            <p role="alert" className="cor-aviso" data-testid="cartaz-agenda-falta">
              {t(faltaAgenda)}
            </p>
          )}
          <fieldset className="precario-acoes">
            <legend className="precario-sub">{t("web_imagem_telemovel")}</legend>
            {(["quadrada", "vertical"] as const).map((forma) => (
              <button
                key={forma}
                type="button"
                className="botao secundario"
                data-testid={`cartaz-${forma}`}
                disabled={(!!erro && !semRede) || faltaTitulo}
                {...estado(`cartaz-${forma}.png`)}
                onClick={() =>
                  void descarregar(
                    (x) => api.cartazPng(x, forma),
                    `cartaz-${forma}.png`,
                    `${t("web_fich_cartaz")}-${t(`web_fich_${forma}`)}.png`,
                  )
                }
              >
                {t(`web_imagem_${forma}`)}
              </button>
            ))}
          </fieldset>
          <div className="precario-acoes">
            <button
              type="button"
              className="botao"
              data-testid="cartaz-pdf"
              disabled={(!!erro && !semRede) || faltaTitulo}
              {...estado("cartaz.pdf")}
              onClick={() => void descarregar(api.cartazPdf, "cartaz.pdf", `${t("web_fich_cartaz")}.pdf`)}
            >
              {t("web_precario_pdf")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="cartaz-png"
              disabled={(!!erro && !semRede) || faltaTitulo}
              {...estado("cartaz.png")}
              onClick={() => void descarregar(api.cartazPng, "cartaz.png", `${t("web_fich_cartaz")}.png`)}
            >
              {t("web_precario_imagem")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="cartaz-agenda"
              {...estado("cartaz.ics")}
              onClick={() => void agendar()}
            >
              {t("web_agenda_botao")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="cartaz-recomecar"
              onClick={() => void recomecar()}
            >
              {t("web_precario_recomecar")}
            </button>
          </div>
        </aside>
      </div>
    </div>
  );
}
