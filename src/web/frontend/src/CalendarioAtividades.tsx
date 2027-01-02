import { useEffect, useMemo, useRef, useState } from "react";
import { type AtividadeCalendario, api, type PedidoCalendario, type PrecarioCatalogo } from "./api";
import {
  diaNovo,
  inicial,
  MAX_ATIVIDADES,
  MAX_DIA,
  MAX_DIAS,
  MAX_LOCAL,
  MAX_NOME,
  marcarNaoConta,
  mudarTipoDeDias,
  nomeDoDia,
  nomesDaSemana,
  rascunhoValido,
  removerDia,
  semanaCheia,
  sobreposicoes,
} from "./atividades";
import { dataDeHoje } from "./dataSorteio";
import { guardarBlob, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { useI18n } from "./i18n";
import { Back, LigacaoParaRifas } from "./paginas";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";
import { SeletorData } from "./SeletorData";

const CHAVE = "rifas.calendario"; // o rascunho fica só neste browser (nunca no servidor)
const ATRASO_MS = 400;

/**
 * O calendário de atividades (`/calendario-de-atividades`, bloco B7): os dias (uma semana tipo ou dias com data), as atividades (cada uma escrita uma só vez,
 * com os dias em que acontece) e o aspeto (os desenhos do preçário). A pré-visualização é a 1.ª página desenhada pelo servidor (`core/calendario_atividades.py`);
 * o aviso de sobreposições faz-se aqui, com a mesma regra do servidor (`atividades.ts`).
 */
export function CalendarioAtividades() {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const [cat, setCat] = useState<PrecarioCatalogo | null>(null);
  const [linguaDoCatalogo, setLinguaDoCatalogo] = useState(""); // a língua do catálogo que já respondeu (ou falhou)
  const [p, setP] = useState<PedidoCalendario>(() => {
    try {
      const g: unknown = JSON.parse(localStorage.getItem(CHAVE) ?? "null");
      if (rascunhoValido(g)) return g;
    } catch {
      /* sem armazenamento ou rascunho estragado */
    }
    return inicial(t("web_calendario_titulo"), t("web_calendario_atividade"));
  });
  const [previa, setPrevia] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const [aDesenhar, setADesenhar] = useState(false);
  const contador = useRef(0);
  const semana = useMemo(() => nomesDaSemana(lingua), [lingua]);
  const comDatas = p.dias.some((d) => d.data);
  const cheia = semanaCheia(p);
  const avisos = sobreposicoes(p);
  const chave = JSON.stringify(p);

  // os desenhos (e os formatos) são os do preçário: o catálogo traz os nomes na língua do site
  // biome-ignore lint/correctness/useExhaustiveDependencies: o catálogo pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    api
      .precarioCatalogo(new Date().getMonth() + 1)
      .then((c) => {
        if (!ativo) return;
        setCat(c);
        setLinguaDoCatalogo(lingua);
      })
      // sem catálogo só não se escolhe o desenho (fica o de omissão)
      .catch(() => ativo && setLinguaDoCatalogo(lingua));
    return () => {
      ativo = false;
    };
  }, [lingua, tentativa]);

  // o título e a atividade com que a página abre: na língua do site, ou em inglês quando o PDF não tem letra para ela (#526)
  const doCatalogo = linguaDoCatalogo === lingua ? cat?.textos_pdf : undefined;
  const tituloInicial = doCatalogo?.web_calendario_titulo ?? t("web_calendario_titulo");
  const atividadeInicial = doCatalogo?.web_calendario_atividade ?? t("web_calendario_atividade");
  // outra língua (ou chegou o catálogo): o que ninguém mexeu passa a estar nela
  const anteriores = useRef({ titulo: t("web_calendario_titulo"), atividade: t("web_calendario_atividade") });
  useEffect(() => {
    const antes = anteriores.current;
    if (antes.titulo === tituloInicial && antes.atividade === atividadeInicial) return;
    anteriores.current = { titulo: tituloInicial, atividade: atividadeInicial };
    setP((x) => ({
      ...x,
      titulo: x.titulo === antes.titulo ? tituloInicial : x.titulo,
      atividades: x.atividades.map((a) =>
        a.nome === antes.atividade ? { ...a, nome: atividadeInicial } : a,
      ),
    }));
  }, [tituloInicial, atividadeInicial]);

  // biome-ignore lint/correctness/useExhaustiveDependencies: `chave` resume o pedido inteiro
  useEffect(() => {
    try {
      // o ponto de partida não se guarda: ao voltar, abre na língua em que o site estiver
      if (chave === JSON.stringify(inicial(tituloInicial, atividadeInicial))) localStorage.removeItem(CHAVE);
      else localStorage.setItem(CHAVE, chave);
    } catch {
      /* sem armazenamento */
    }
    // sem saber com que textos a página abre, o pedido podia levar letras que o PDF não tem
    if (linguaDoCatalogo !== lingua) return;
    const ctl = new AbortController();
    const eu = ++contador.current;
    setADesenhar(true);
    const espera = setTimeout(() => {
      api
        .calendarioPrevia(p, ctl.signal)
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
  }, [chave, lingua, linguaDoCatalogo, tentativa]);

  const mudar = (m: Partial<PedidoCalendario>) => setP((x) => ({ ...x, ...m }));
  const mudarDia = (i: number, m: Partial<PedidoCalendario["dias"][number]>) =>
    setP((x) => ({ ...x, dias: x.dias.map((d, k) => (k === i ? { ...d, ...m } : d)) }));
  const mudarAtividade = (i: number, m: Partial<AtividadeCalendario>) =>
    setP((x) => ({ ...x, atividades: x.atividades.map((a, k) => (k === i ? { ...a, ...m } : a)) }));

  const acrescentarDia = () => setP((x) => ({ ...x, dias: [...x.dias, diaNovo(x, dataDeHoje())] }));

  const acrescentarAtividade = () =>
    setP((x) => ({
      ...x,
      atividades: [
        ...x.atividades,
        {
          nome: "",
          inicio: "",
          fim: "",
          local: "",
          // o primeiro dia que conta: num feriado ficava marcada e sem se poder desmarcar (#527)
          dias: x.dias.some((d) => d.conta) ? [x.dias.findIndex((d) => d.conta)] : [],
          destaque: false,
          periodo: "",
        },
      ],
    }));

  const descarregar = async () => {
    try {
      guardarBlob(await api.calendarioPdf(p), `${t("web_fich_calendario")}.pdf`);
    } catch (x) {
      aviso(textoDoErro(x, t));
    }
  };

  const recomecar = async () => {
    const novo = inicial(tituloInicial, atividadeInicial);
    const mexido = chave !== JSON.stringify(novo);
    if (mexido && !(await confirmar(t("web_confirmar_apagar"), t("web_precario_recomecar")))) return;
    setP(novo); // o rascunho guardado segue-o
  };

  const desenhos = cat?.desenhos ?? [];
  const formatos = (cat?.formatos ?? ["A5", "A4", "A3"]).filter((f) => f !== "A6x4"); // sem os cartões de mesa do preçário

  return (
    <div className="pagina precario calendario-atividades">
      <article className="cartao texto-pagina" data-testid="calendario">
        <h1>{t("web_calendario_titulo")}</h1>
        <p className="texto-longo">{t("web_calendario_intro")}</p>
        <p>
          <Back /> <LigacaoParaRifas />
        </p>
      </article>
      <div className="precario-grelha">
        <div className="precario-editor">
          <section className="cartao texto-pagina">
            <h2>{t("web_calendario_dias")}</h2>
            <fieldset className="calendario-tipo">
              <legend className="so-leitores">{t("web_calendario_dias")}</legend>
              <label className="precario-caixa">
                <input
                  type="radio"
                  name="calendario-tipo"
                  data-testid="calendario-semana-tipo"
                  checked={!comDatas}
                  onChange={() => setP((x) => mudarTipoDeDias(x, false, dataDeHoje()))}
                />
                {t("web_calendario_semana_tipo")}
              </label>
              <label className="precario-caixa">
                <input
                  type="radio"
                  name="calendario-tipo"
                  data-testid="calendario-com-datas"
                  checked={comDatas}
                  onChange={() => setP((x) => mudarTipoDeDias(x, true, dataDeHoje()))}
                />
                {t("web_calendario_com_datas")}
              </label>
            </fieldset>
            <ol className="calendario-lista">
              {p.dias.map((d, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: os dias não têm identificador próprio (o índice é o que as atividades usam)
                <li key={i} className="calendario-linha" data-testid={`calendario-dia-${i}`}>
                  {comDatas ? (
                    <SeletorData
                      valor={d.data}
                      aoMudar={(iso) => mudarDia(i, { data: iso })}
                      rotulo={t("web_calendario_data")}
                      testid={`calendario-dia-${i}-data`}
                    />
                  ) : (
                    <label>
                      {t("web_calendario_dia")}
                      <select
                        data-testid={`calendario-dia-${i}-semana`}
                        value={d.semana}
                        onChange={(ev) => mudarDia(i, { semana: Number(ev.target.value) })}
                      >
                        {semana.map((nome, s) => (
                          <option key={nome} value={s}>
                            {nome}
                          </option>
                        ))}
                      </select>
                    </label>
                  )}
                  <label>
                    {t("web_calendario_nome_dia")}
                    <input
                      data-testid={`calendario-dia-${i}-titulo`}
                      maxLength={MAX_DIA}
                      value={d.titulo}
                      onChange={(ev) => mudarDia(i, { titulo: ev.target.value })}
                    />
                  </label>
                  <label className="precario-caixa">
                    <input
                      type="checkbox"
                      data-testid={`calendario-dia-${i}-nao-conta`}
                      checked={!d.conta}
                      onChange={(ev) => setP((x) => marcarNaoConta(x, i, !ev.target.checked))}
                    />
                    {t("web_calendario_nao_conta")}
                  </label>
                  <button
                    type="button"
                    className="botao secundario"
                    data-testid={`calendario-dia-${i}-remover`}
                    disabled={p.dias.length <= 1}
                    onClick={() => setP((x) => removerDia(x, i))}
                  >
                    {t("web_calendario_remover")}
                  </button>
                </li>
              ))}
            </ol>
            <button
              type="button"
              className="botao secundario"
              data-testid="calendario-mais-dia"
              disabled={p.dias.length >= MAX_DIAS || cheia}
              aria-describedby={cheia ? "calendario-semana-cheia" : undefined}
              onClick={acrescentarDia}
            >
              {t("web_calendario_mais_dia")}
            </button>
            {cheia && (
              <p id="calendario-semana-cheia" className="suave" data-testid="calendario-semana-cheia">
                {t("web_calendario_semana_cheia")}
              </p>
            )}
            {!comDatas && (
              <label className="precario-caixa">
                <input
                  type="checkbox"
                  data-testid="calendario-domingo"
                  checked={p.domingo_primeiro}
                  onChange={(ev) => mudar({ domingo_primeiro: ev.target.checked })}
                />
                {t("web_calendario_domingo")}
              </label>
            )}
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_calendario_atividades")}</h2>
            <ol className="calendario-lista">
              {p.atividades.map((a, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: as atividades não têm identificador próprio
                <li key={i} className="calendario-atividade" data-testid={`calendario-atividade-${i}`}>
                  <div className="precario-opcoes">
                    <label className="calendario-nome">
                      {t("web_calendario_atividade")}
                      <input
                        data-testid={`calendario-atividade-${i}-nome`}
                        maxLength={MAX_NOME}
                        value={a.nome}
                        onChange={(ev) => mudarAtividade(i, { nome: ev.target.value })}
                      />
                    </label>
                    <fieldset className="calendario-tipo">
                      <legend className="so-leitores">{t("web_calendario_inicio")}</legend>
                      <label className="precario-caixa">
                        <input
                          type="radio"
                          name={`calendario-atividade-${i}-tipo-hora`}
                          data-testid={`calendario-atividade-${i}-hora-exata`}
                          checked={!a.periodo}
                          onChange={() => mudarAtividade(i, { periodo: "" })}
                        />
                        {t("web_calendario_hora_exata")}
                      </label>
                      <label className="precario-caixa">
                        <input
                          type="radio"
                          name={`calendario-atividade-${i}-tipo-hora`}
                          data-testid={`calendario-atividade-${i}-manha`}
                          checked={a.periodo === "manha"}
                          onChange={() => mudarAtividade(i, { periodo: "manha", inicio: "", fim: "" })}
                        />
                        {t("web_calendario_manha")}
                      </label>
                      <label className="precario-caixa">
                        <input
                          type="radio"
                          name={`calendario-atividade-${i}-tipo-hora`}
                          data-testid={`calendario-atividade-${i}-tarde`}
                          checked={a.periodo === "tarde"}
                          onChange={() => mudarAtividade(i, { periodo: "tarde", inicio: "", fim: "" })}
                        />
                        {t("web_calendario_tarde")}
                      </label>
                    </fieldset>
                    {!a.periodo && (
                      <>
                        <label>
                          {t("web_calendario_inicio")}
                          <input
                            data-testid={`calendario-atividade-${i}-inicio`}
                            inputMode="numeric"
                            placeholder="10:00"
                            maxLength={5}
                            value={a.inicio}
                            onChange={(ev) => mudarAtividade(i, { inicio: ev.target.value })}
                          />
                        </label>
                        <label>
                          {t("web_calendario_fim")}
                          <input
                            data-testid={`calendario-atividade-${i}-fim`}
                            inputMode="numeric"
                            placeholder="11:00"
                            maxLength={5}
                            value={a.fim}
                            onChange={(ev) => mudarAtividade(i, { fim: ev.target.value })}
                          />
                        </label>
                      </>
                    )}
                    <label>
                      {t("web_calendario_local")}
                      <input
                        data-testid={`calendario-atividade-${i}-local`}
                        maxLength={MAX_LOCAL}
                        value={a.local}
                        onChange={(ev) => mudarAtividade(i, { local: ev.target.value })}
                      />
                    </label>
                  </div>
                  <fieldset className="calendario-dias-da-atividade">
                    <legend>{t("web_calendario_dias")}</legend>
                    {p.dias.map((d, k) => (
                      // biome-ignore lint/suspicious/noArrayIndexKey: o índice do dia é o que a atividade guarda
                      <label key={k} className="precario-caixa">
                        <input
                          type="checkbox"
                          data-testid={`calendario-atividade-${i}-dia-${k}`}
                          checked={a.dias.includes(k)}
                          disabled={!d.conta && !a.dias.includes(k)}
                          onChange={(ev) =>
                            mudarAtividade(i, {
                              dias: ev.target.checked
                                ? [...a.dias, k].sort((x, y) => x - y)
                                : a.dias.filter((x) => x !== k),
                            })
                          }
                        />
                        {nomeDoDia(d, lingua)}
                      </label>
                    ))}
                  </fieldset>
                  <div className="calendario-acoes-atividade">
                    <label className="precario-caixa">
                      <input
                        type="checkbox"
                        data-testid={`calendario-atividade-${i}-destaque`}
                        checked={a.destaque}
                        onChange={(ev) => mudarAtividade(i, { destaque: ev.target.checked })}
                      />
                      {t("web_calendario_destaque")}
                    </label>
                    <button
                      type="button"
                      className="botao secundario"
                      data-testid={`calendario-atividade-${i}-remover`}
                      disabled={p.atividades.length <= 1}
                      onClick={() =>
                        setP((x) => ({ ...x, atividades: x.atividades.filter((_, k) => k !== i) }))
                      }
                    >
                      {t("web_calendario_remover")}
                    </button>
                  </div>
                </li>
              ))}
            </ol>
            <button
              type="button"
              className="botao secundario"
              data-testid="calendario-mais-atividade"
              disabled={p.atividades.length >= MAX_ATIVIDADES}
              onClick={acrescentarAtividade}
            >
              {t("web_calendario_mais_atividade")}
            </button>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_precario_aspeto")}</h2>
            {desenhos.length > 0 && (
              <label>
                {t("web_precario_aspeto")}
                <select
                  data-testid="calendario-desenho"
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
              {t("web_precario_campo_titulo")}
              <input
                data-testid="calendario-titulo"
                maxLength={cat?.limites.titulo ?? 40}
                value={p.titulo}
                onChange={(ev) => mudar({ titulo: ev.target.value })}
              />
            </label>
            <label>
              {t("web_precario_campo_subtitulo")}
              <input
                data-testid="calendario-subtitulo"
                maxLength={cat?.limites.subtitulo ?? 60}
                value={p.subtitulo}
                onChange={(ev) => mudar({ subtitulo: ev.target.value })}
              />
            </label>
            <label>
              {t("web_precario_campo_rodape")}
              <input
                data-testid="calendario-rodape"
                maxLength={cat?.limites.rodape ?? 80}
                value={p.rodape}
                onChange={(ev) => mudar({ rodape: ev.target.value })}
              />
            </label>
            <div className="precario-opcoes">
              <label>
                {t("web_calendario_disposicao")}
                <select
                  data-testid="calendario-disposicao"
                  value={p.disposicao}
                  onChange={(ev) => mudar({ disposicao: ev.target.value })}
                >
                  <option value="lista">{t("web_calendario_lista")}</option>
                  <option value="grelha">{t("web_calendario_grelha")}</option>
                </select>
              </label>
              <label>
                {t("web_precario_formato")}
                <select
                  data-testid="calendario-formato"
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
              <label>
                {t("web_precario_horizontal")} / {t("web_precario_vertical")}
                <select
                  data-testid="calendario-orientacao"
                  value={p.orientacao}
                  onChange={(ev) => mudar({ orientacao: ev.target.value })}
                >
                  <option value="horizontal">{t("web_precario_horizontal")}</option>
                  <option value="vertical">{t("web_precario_vertical")}</option>
                </select>
              </label>
            </div>
            <label className="precario-caixa">
              <input
                type="checkbox"
                data-testid="calendario-mostrar-fim"
                checked={p.mostrar_fim}
                onChange={(ev) => mudar({ mostrar_fim: ev.target.checked })}
              />
              {t("web_calendario_mostrar_fim")}
            </label>
            <label className="precario-caixa">
              <input
                type="checkbox"
                data-testid="calendario-mostrar-local"
                checked={p.mostrar_local}
                onChange={(ev) => mudar({ mostrar_local: ev.target.checked })}
              />
              {t("web_calendario_mostrar_local")}
            </label>
          </section>
        </div>

        <aside className="precario-previa cartao texto-pagina" aria-live="polite">
          <h2>{t("web_calendario_previa")}</h2>
          {previa ? (
            <img
              className={`precario-imagem${aDesenhar ? " a-desenhar" : ""}`}
              src={previa}
              alt={t("web_calendario_previa")}
              data-testid="calendario-previa"
              width={595}
              height={842}
            />
          ) : (
            !erro && <p aria-busy="true">{t("web_precario_a_desenhar")}</p>
          )}
          {erro && (
            <p role="alert" data-testid="calendario-erro">
              {erro}
            </p>
          )}
          {avisos.map((s) => (
            <p
              key={`${s.dia}-${s.a}-${s.b}`}
              className="calendario-aviso"
              data-testid="calendario-sobreposicao"
            >
              {t("web_calendario_sobreposicao", {
                a: s.a,
                b: s.b,
                dia: p.dias[s.dia]
                  ? nomeDoDia(p.dias[s.dia] as PedidoCalendario["dias"][number], lingua)
                  : "",
              })}
            </p>
          ))}
          <div className="precario-acoes">
            <button
              type="button"
              className="botao"
              data-testid="calendario-pdf"
              disabled={!!erro && !semRede}
              {...estado("pdf")}
              onClick={() => void correr("pdf", descarregar)}
            >
              {t("web_precario_pdf")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="calendario-recomecar"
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
