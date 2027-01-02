import { type ReactNode, type RefObject, useEffect, useRef, useState } from "react";
import {
  api,
  type Calculo,
  type Campos,
  type Cor,
  ErroApi,
  ErroRede,
  type Ficheiro,
  type Sessao,
} from "./api";
import { guardarBlob } from "./descarga";
import { EtiquetasNumeradas } from "./EtiquetasNumeradas";
import { MAX_VERSO, PADRAO, PAPEIS, PICOTADAS } from "./formulario";
import { Galeria } from "./Galeria";
import { localeDe, useI18n } from "./i18n";
import { Icone, type NomeIcone } from "./icones";
import { MarcaPropria } from "./MarcaPropria";
import { NomesBilhetes } from "./NomesBilhetes";
import { Recolhido } from "./Recolhido";
import { Ligacao } from "./rota";
import type { Ocupado } from "./sessao";

const COR_DO_ESTADO: Record<Ficheiro["estado"], Cor> = {
  vazio: "suave",
  precisa: "erro",
  ok: "ok",
  erro: "erro",
};

const ICONE_DO_PASSO: Record<number, NomeIcone> = {
  1: "template",
  2: "algarismos",
  3: "bilhete",
  4: "destino",
};

/** Um passo é um bilhete: insígnia colorida com o ícone, o título, e o número do passo como o número do bilhete. */
export function Cartao({
  passo,
  titulo,
  feito = false,
  children,
}: {
  passo: number;
  titulo: string;
  /** O passo está concluído: um visto (com o texto para quem não vê, #572). */
  feito?: boolean;
  children: ReactNode;
}) {
  const { t } = useI18n();
  return (
    <section className={`cartao passo passo-${passo}`} aria-label={titulo}>
      <h2>
        <span className="insignia">
          <Icone nome={ICONE_DO_PASSO[passo] ?? "bilhete"} tamanho={22} />
        </span>
        <span className="titulo-passo">{titulo}</span>
        {feito && (
          <span className="feito" data-testid={`feito-${passo}`}>
            <span aria-hidden="true">✓</span>
            <span className="so-leitores">{t("web_passo_feito")}</span>
          </span>
        )}
        <span className="numero" aria-hidden="true">
          {passo}
        </span>
      </h2>
      {children}
    </section>
  );
}

function Estado({
  cor,
  testid,
  id,
  anunciar = false,
  children,
}: {
  cor: Cor;
  testid: string;
  id?: string;
  /** Um leitor de ecrã lê o texto quando ele muda. */
  anunciar?: boolean;
  children: ReactNode;
}) {
  return (
    <p className={`estado cor-${cor}`} data-testid={testid} id={id} role={anunciar ? "status" : undefined}>
      {children}
    </p>
  );
}

/** Porque é que um campo tem de ser corrigido, logo por baixo dele (o campo aponta para aqui com `aria-describedby`). */
function ErroDoCampo({ id, children }: { id: string; children: ReactNode }) {
  return (
    <p className="erro-campo" id={id} data-testid={id}>
      {children}
    </p>
  );
}

/** Escolher um ficheiro (botão ou arrastar). No servidor o tipo REAL é verificado pelos bytes, não pela extensão. */
function Carregar({
  rotulo,
  aceita,
  desativado,
  testid,
  aoEscolher,
}: {
  rotulo: string;
  aceita: string;
  desativado: boolean;
  testid: string;
  aoEscolher: (f: File) => void;
}) {
  const entrada = useRef<HTMLInputElement>(null);
  const zona = useRef<HTMLDivElement>(null);
  const [por_cima, setPorCima] = useState(false);

  // arrastar um ficheiro para a zona (ouvintes no elemento: um <div> com eventos de rato não é acessível por si)
  useEffect(() => {
    const el = zona.current;
    if (!el) return;
    const sobre = (e: Event) => {
      e.preventDefault();
      setPorCima(true);
    };
    const saiu = () => setPorCima(false);
    const largou = (e: Event) => {
      e.preventDefault();
      setPorCima(false);
      const f = (e as globalThis.DragEvent).dataTransfer?.files[0];
      if (f && !desativado) aoEscolher(f);
    };
    el.addEventListener("dragover", sobre);
    el.addEventListener("dragleave", saiu);
    el.addEventListener("drop", largou);
    return () => {
      el.removeEventListener("dragover", sobre);
      el.removeEventListener("dragleave", saiu);
      el.removeEventListener("drop", largou);
    };
  }, [desativado, aoEscolher]);

  return (
    <div ref={zona} className={`carregar${por_cima ? " por-cima" : ""}`}>
      <button
        type="button"
        className="secundario"
        disabled={desativado}
        onClick={() => entrada.current?.click()}
      >
        <Icone nome="carregar" />
        {rotulo}
      </button>
      <input
        ref={entrada}
        type="file"
        accept={aceita}
        hidden
        aria-label={rotulo}
        data-testid={testid}
        onChange={(e) => {
          const f = e.target.files?.[0];
          e.target.value = ""; // permite escolher o mesmo ficheiro outra vez
          if (f) aoEscolher(f);
        }}
      />
    </div>
  );
}

interface PropsComuns {
  sessao: Sessao | null;
  ocupado: Ocupado;
  /** a gerar: nada se carrega nem se apaga */
  bloqueado: boolean;
}

export function CartaoTemplate({
  sessao,
  ocupado,
  bloqueado,
  campos,
  calculo,
  mudar,
  perdeuFicheiros,
  erroAoAbrir,
  aoEscolher,
  aoAlternarGaleria,
  desenhoPedido,
}: PropsComuns & {
  /** O desenho da galeria que veio no endereço ("" = nenhum). */
  desenhoPedido: string;
  aoAlternarGaleria: (aberta: boolean) => void;
  campos: Campos;
  calculo: Calculo | null;
  /** A sessão expirou com ficheiros lá dentro: diz-se aqui, onde se carregam de novo. */
  perdeuFicheiros: boolean;
  /** Porque não se conseguiu abrir a sessão ao entrar; vazio = está tudo bem. */
  erroAoAbrir: string;
  mudar: (c: keyof Campos, v: string) => void;
  aoEscolher: (f: File) => void;
}) {
  const { t, lingua } = useI18n();
  const ficheiro = sessao?.template;
  const folha = sessao?.info?.tem_folha ? calculo?.folha : null;
  return (
    <Cartao passo={1} titulo={t("c1_titulo")} feito={ficheiro?.estado === "ok"}>
      {perdeuFicheiros && (
        <p role="alert" className="cor-aviso" data-testid="sessao-perdida">
          {t("web_sessao_expirada")}
        </p>
      )}
      {erroAoAbrir && (
        <p role="alert" className="cor-aviso" data-testid="sessao-por-abrir">
          {erroAoAbrir}
        </p>
      )}
      <Carregar
        rotulo={`${t("escolher")}  (${t("c1_placeholder")})`}
        aceita=".pdf,application/pdf"
        desativado={bloqueado || ocupado === "template"}
        testid="upload-template"
        aoEscolher={aoEscolher}
      />
      {ocupado === "template" ? (
        <Estado cor="suave" testid="estado-template" anunciar>
          {t("c1_analisar")}
        </Estado>
      ) : (
        <Estado cor={ficheiro ? COR_DO_ESTADO[ficheiro.estado] : "suave"} testid="estado-template" anunciar>
          {ficheiro?.texto ?? t("web_c1_vazio")}
        </Estado>
      )}
      <Galeria
        desativado={bloqueado || ocupado !== null}
        campos={campos}
        mudarPreco={(v) => mudar("preco", v)}
        aoAlternar={aoAlternarGaleria}
        pedido={desenhoPedido}
      />
      <EtiquetasNumeradas
        desativado={bloqueado || ocupado !== null}
        aoUsar={(barras) => mudar("barras", barras ? "1" : "")}
      />
      <p className="suave">
        <Ligacao para="/editor" className="editor-ligacao" data-testid="ligacao-editor">
          {t("web_editor")} <span className="seta">→</span>
        </Ligacao>
      </p>
      {/* depois das duas vias (o ficheiro próprio e os desenhos prontos): primeiro o que fazer, a seguir o que confirmar */}
      <p className="suave dica" data-testid="aviso-licenca">
        {t("web_aviso_licenca")}
      </p>
      {sessao?.info?.tem_folha && (
        <div className="folha">
          <p className="suave">{t("lay_info")}</p>
          <label>
            {t("web_picotada")}
            <select
              value={campos.picotada}
              onChange={(e) => mudar("picotada", e.target.value)}
              data-testid="picotada"
            >
              <option value="">{t("web_picotada_nenhuma")}</option>
              {PICOTADAS.map((f) => (
                <option key={f.id} value={f.id}>
                  {t("web_picotada_formato", {
                    w: f.w.toLocaleString(localeDe(lingua)),
                    h: f.h.toLocaleString(localeDe(lingua)),
                    n: f.n,
                    papel: f.papel,
                  })}
                  {f.talao ? ` · ${t("web_picotada_talao")}` : ""}
                </option>
              ))}
            </select>
          </label>
          {campos.picotada ? (
            <Desvio
              id={sessao.sessao}
              campos={campos}
              mudar={mudar}
              bloqueado={bloqueado || Boolean(folha?.erro)}
            />
          ) : (
            <>
              <div className="linha">
                <label>
                  {t("lay_papel")}
                  <select
                    value={campos.papel}
                    onChange={(e) => mudar("papel", e.target.value)}
                    data-testid="papel"
                  >
                    {PAPEIS.map((p) => (
                      <option key={p} value={p}>
                        {p}
                      </option>
                    ))}
                  </select>
                </label>
                <label>
                  {t("lay_margem")}
                  <input
                    value={campos.margem}
                    onChange={(e) => mudar("margem", e.target.value)}
                    inputMode="numeric"
                    data-testid="margem"
                    aria-invalid={folha?.erro === true && folha.campo === "margem"}
                    aria-describedby={folha?.erro && folha.campo === "margem" ? "texto-folha" : undefined}
                  />
                </label>
                <label>
                  {t("lay_por_folha")}
                  <input
                    value={campos.porfolha}
                    onChange={(e) => mudar("porfolha", e.target.value)}
                    inputMode="numeric"
                    data-testid="porfolha"
                    aria-invalid={folha?.erro === true && folha.campo === "porfolha"}
                    aria-describedby={folha?.erro && folha.campo === "porfolha" ? "texto-folha" : undefined}
                  />
                </label>
              </div>
              <label className="opcao">
                <input
                  type="checkbox"
                  checked={campos.marcas === "1"}
                  onChange={(e) => mudar("marcas", e.target.checked ? "1" : "")}
                  data-testid="marcas"
                />
                {t("web_marcas")}
              </label>
            </>
          )}
          {folha && (
            <Estado
              cor={folha.erro ? "erro" : folha.aviso ? "aviso" : "suave"}
              testid="texto-folha"
              id="texto-folha"
            >
              {folha.texto}
            </Estado>
          )}
        </div>
      )}
    </Cartao>
  );
}

/** #505: o desvio da impressora e a página de teste da folha picotada. */
function Desvio({
  id,
  campos,
  mudar,
  bloqueado,
}: {
  id: string;
  campos: Campos;
  mudar: (c: keyof Campos, v: string) => void;
  bloqueado: boolean;
}) {
  const { t } = useI18n();
  const [erro, setErro] = useState("");
  const descarregar = async () => {
    setErro("");
    try {
      guardarBlob(await api.folhaDeTestePdf(id, campos), `${t("web_fich_teste")}.pdf`);
    } catch (e) {
      if (e instanceof ErroApi) setErro(e.message);
      else if (e instanceof ErroRede) setErro(t("web_erro_rede"));
      else throw e;
    }
  };
  return (
    <>
      <div className="linha">
        {(["desvio_x", "desvio_y"] as const).map((k) => (
          <label key={k}>
            {t(`web_${k}`)}
            {/* sem `inputMode`: o teclado numérico do telemóvel não tem o sinal de menos */}
            <input
              value={campos[k]}
              onChange={(e) => mudar(k, e.target.value)}
              placeholder="0"
              maxLength={8}
              data-testid={k}
            />
          </label>
        ))}
      </div>
      <p className="suave dica">{t("web_desvio_dica")}</p>
      <button
        type="button"
        className="texto"
        disabled={bloqueado}
        onClick={() => void descarregar()}
        data-testid="folha-de-teste"
      >
        <Icone nome="descarregar" />
        {t("web_folha_teste")}
      </button>
      {erro && (
        <Estado cor="erro" testid="erro-folha-de-teste">
          {erro}
        </Estado>
      )}
    </>
  );
}

export function CartaoAlgarismos({
  sessao,
  ocupado,
  bloqueado,
  aoEscolher,
  aoPedirAjuda,
  lembrado = "",
  galeriaAberta,
}: PropsComuns & {
  aoEscolher: (f: File) => void;
  aoPedirAjuda: ReactNode;
  lembrado?: string;
  galeriaAberta: boolean;
}) {
  const { t } = useI18n();
  const ficheiro = sessao?.algarismos;
  // ainda não se enviou nada: tanto pode vir um modelo próprio (que precisa dos algarismos) como um desenho da galeria (que já os traz)
  const nadaEnviado =
    (sessao?.template.estado ?? "vazio") === "vazio" &&
    (ficheiro?.estado ?? "vazio") === "vazio" &&
    !ficheiro?.nome;
  // já preenchido (upload manual ou a galeria, que o faz sozinha), ou a caminho disso com a galeria aberta: «(obrigatório)» não faz sentido
  const titulo =
    ficheiro?.estado === "ok" || (nadaEnviado && galeriaAberta)
      ? t("c2_titulo_sem_obrigatorio")
      : t("c2_titulo");
  return (
    <Cartao passo={2} titulo={titulo} feito={ficheiro?.estado === "ok"}>
      <Carregar
        rotulo={`${t("escolher")}  (${t("c2_placeholder")})`}
        aceita=".pdf,.png,.jpg,.jpeg,application/pdf,image/png,image/jpeg"
        desativado={bloqueado || ocupado === "algarismos"}
        testid="upload-algarismos"
        aoEscolher={aoEscolher}
      />
      {ocupado === "algarismos" ? (
        <Estado cor="suave" testid="estado-algarismos" anunciar>
          {t("c2_analisar")}
        </Estado>
      ) : (
        <Estado cor={ficheiro ? COR_DO_ESTADO[ficheiro.estado] : "suave"} testid="estado-algarismos" anunciar>
          {nadaEnviado ? t("web_c2_galeria") : ficheiro?.texto}
        </Estado>
      )}
      {lembrado && ficheiro?.estado === "ok" && (
        <p className="suave" data-testid="algarismos-lembrados">
          {t("web_algarismos_lembrados", { nome: lembrado })}
        </p>
      )}
      {aoPedirAjuda}
    </Cartao>
  );
}

/** Os campos de «Números» que ficam em «Mais opções» (#571). */
const OPCOES_AVANCADAS: readonly (keyof Campos)[] = [
  "modo",
  "max_ficheiro",
  "prefixos",
  "saltar",
  "sufixo",
  "passo",
  "cor_serie",
  "por_pilha",
  "verso",
  "cor_numeros",
  "barras",
  "assinatura",
  "qr",
  "logo_posicao",
  "logo_tamanho",
  "preco",
];

export function CartaoNumeros({
  campos,
  calculo,
  mudar,
  pronto = false,
  temLista = false,
}: {
  campos: Campos;
  calculo: Calculo | null;
  mudar: (c: keyof Campos, v: string) => void;
  /** Há modelo e algarismos: só então este passo conta como concluído. */
  pronto?: boolean;
  /** Há uma lista de textos por bilhete ou um logótipo: as opções mostram-se. */
  temLista?: boolean;
}) {
  const { t } = useI18n();
  const resumo = calculo?.resumo;
  const receita = calculo?.receita;
  const mau = resumo?.campo;
  /** O estado de cada campo: o que está mal aponta para o erro por baixo dele; os outros, para o resumo. */
  const estado = (campo: keyof Campos, dica = "") => ({
    "aria-invalid": mau === campo,
    "aria-describedby": [dica, mau === campo ? "erro-numeros" : "resumo-numeros"].filter(Boolean).join(" "),
  });
  const temOpcoes =
    OPCOES_AVANCADAS.some((c) => campos[c] !== PADRAO[c]) ||
    (!!mau && OPCOES_AVANCADAS.includes(mau)) ||
    !!receita?.erro ||
    !!calculo?.qr_aviso ||
    temLista;
  const erroDe = (...campos: (keyof Campos)[]) =>
    mau && campos.includes(mau) && <ErroDoCampo id="erro-numeros">{resumo?.texto}</ErroDoCampo>;
  return (
    <Cartao passo={3} titulo={t("c3_titulo")} feito={pronto && !!resumo && !resumo.campo}>
      <div className="linha">
        <label>
          {t("de")}
          <input
            value={campos.inicio}
            onChange={(e) => mudar("inicio", e.target.value)}
            inputMode="numeric"
            data-testid="de"
            {...estado("inicio")}
          />
        </label>
        <label>
          {t("ate")}
          <input
            value={campos.fim}
            onChange={(e) => mudar("fim", e.target.value)}
            inputMode="numeric"
            data-testid="ate"
            {...estado("fim")}
          />
        </label>
        <label>
          {t("algarismos")}
          <input
            value={campos.digitos}
            onChange={(e) => mudar("digitos", e.target.value)}
            inputMode="numeric"
            data-testid="algarismos"
            {...estado("digitos")}
          />
        </label>
      </div>
      {erroDe("inicio", "fim", "digitos")}
      <Estado cor={resumo?.aviso ? "aviso" : "suave"} testid="resumo" id="resumo-numeros" anunciar>
        {resumo?.texto ?? ""}
      </Estado>
      {/* o que quase ninguém precisa fica recolhido; abre sozinho se já tiver algo preenchido ou com erro (#571) */}
      <Recolhido rotulo={t("web_mais_opcoes")} abrir={temOpcoes} testid="mais-opcoes">
        <fieldset className="modo" data-testid="modo">
          {(["varios", "unico"] as const).map((m) => (
            <label key={m} className="opcao">
              <input
                type="radio"
                name="modo"
                value={m}
                checked={campos.modo === m}
                onChange={() => mudar("modo", m)}
              />
              {t(m === "varios" ? "modo_varios" : "modo_unico")}
            </label>
          ))}
        </fieldset>
        <label>
          {t("max_ficheiro")}
          <input
            value={campos.max_ficheiro}
            onChange={(e) => mudar("max_ficheiro", e.target.value)}
            disabled={campos.modo !== "varios"}
            inputMode="numeric"
            data-testid="max-ficheiro"
            {...estado("max_ficheiro")}
          />
        </label>
        {erroDe("max_ficheiro")}
        <div className="linha extras">
          <label>
            {t("web_prefixos")}
            <input
              value={campos.prefixos}
              onChange={(e) => mudar("prefixos", e.target.value)}
              placeholder="A-   /   A-, B-, C-"
              maxLength={120}
              autoComplete="off"
              data-testid="prefixos"
              {...estado("prefixos", "dica-prefixos")}
            />
          </label>
          <label>
            {t("web_saltar")}
            <input
              value={campos.saltar}
              onChange={(e) => mudar("saltar", e.target.value)}
              placeholder="13, 100-110"
              maxLength={300}
              autoComplete="off"
              data-testid="saltar"
              {...estado("saltar")}
            />
          </label>
        </div>
        {erroDe("prefixos", "saltar")}
        <p className="suave dica" id="dica-prefixos">
          {t("web_prefixos_dica")}
        </p>
        <div className="linha extras">
          <label>
            {t("web_sufixo")}
            <input
              value={campos.sufixo}
              onChange={(e) => mudar("sufixo", e.target.value)}
              placeholder="-A"
              maxLength={20}
              autoComplete="off"
              data-testid="sufixo"
              {...estado("sufixo", "dica-sufixo")}
            />
          </label>
          <label>
            {t("web_passo")}
            <input
              value={campos.passo}
              onChange={(e) => mudar("passo", e.target.value)}
              inputMode="numeric"
              maxLength={20}
              autoComplete="off"
              data-testid="passo"
              {...estado("passo", "dica-passo")}
            />
          </label>
        </div>
        {erroDe("sufixo", "passo")}
        <p className="suave dica">
          <span id="dica-sufixo">{t("web_sufixo_dica")}</span>{" "}
          <span id="dica-passo">{t("web_passo_dica")}</span>
        </p>
        <label className="opcao">
          <input
            type="checkbox"
            checked={campos.cor_serie === "1"}
            onChange={(e) => mudar("cor_serie", e.target.checked ? "1" : "")}
            data-testid="cor-serie"
          />
          {t("web_cor_serie")}
        </label>
        <fieldset className="modo" aria-describedby="dica-ordem" data-testid="ordem">
          <legend>{t("web_ordem")}</legend>
          {(["", "1"] as const).map((v) => (
            <label key={v} className="opcao">
              <input
                type="radio"
                name="ordem"
                value={v}
                checked={(campos.por_pilha === "1" ? "1" : "") === v}
                onChange={() => mudar("por_pilha", v)}
                data-testid={v ? "ordem-pilha" : "ordem-folha"}
              />
              {t(v ? "web_ordem_pilha" : "web_ordem_folha")}
            </label>
          ))}
        </fieldset>
        <p className="suave dica" id="dica-ordem">
          {t("web_ordem_dica")}
        </p>
        <label>
          {t("web_verso")}
          <textarea
            value={campos.verso}
            onChange={(e) => mudar("verso", e.target.value)}
            rows={3}
            maxLength={MAX_VERSO}
            autoComplete="off"
            className="texto-verso"
            data-testid="verso"
            {...estado("verso", "dica-verso")}
          />
        </label>
        {erroDe("verso")}
        <p className="suave dica" id="dica-verso">
          {t("web_verso_dica")}
          {campos.verso.trim() && ` ${t("web_verso_imprimir")}`}
        </p>
        <NomesBilhetes calculo={calculo} mudarFim={(ate) => mudar("fim", ate)} />
        <MarcaPropria campos={campos} mudar={mudar} qrAviso={calculo?.qr_aviso} />
        <label>
          {t("web_preco_cada")}
          <input
            value={campos.preco}
            onChange={(e) => mudar("preco", e.target.value)}
            placeholder={receita?.exemplo}
            inputMode="decimal"
            maxLength={20}
            autoComplete="off"
            aria-invalid={!!receita?.erro}
            aria-describedby={receita?.erro ? "erro-preco" : "receita"}
            data-testid="preco"
          />
        </label>
        {receita?.erro && <ErroDoCampo id="erro-preco">{receita.erro}</ErroDoCampo>}
        <p className="receita" id="receita" role="status" data-testid="receita">
          {receita?.texto}
        </p>
        {receita?.texto && (
          <Ligacao para="/calculadora-de-rifa" className="ajuda" data-testid="ligacao-calculadora">
            {t("web_calculadora")} <span className="seta">→</span>
          </Ligacao>
        )}
      </Recolhido>
    </Cartao>
  );
}

export function CartaoDestino({
  campos,
  mudar,
  faltaNome,
  caixaDoNome,
}: {
  campos: Campos;
  mudar: (c: keyof Campos, v: string) => void;
  /** Carregou-se em «Gerar PDFs» sem nome: diz-se por baixo do campo. */
  faltaNome: boolean;
  caixaDoNome: RefObject<HTMLInputElement | null>;
}) {
  const { t } = useI18n();
  return (
    <Cartao passo={4} titulo={t("c4_titulo")} feito={!!campos.nome.trim()}>
      <label>
        {t("nome_ficheiros")}
        <input
          ref={caixaDoNome}
          value={campos.nome}
          onChange={(e) => mudar("nome", e.target.value)}
          placeholder={t("nome_placeholder")}
          maxLength={200}
          aria-required="true"
          aria-invalid={faltaNome}
          aria-describedby={faltaNome ? "erro-nome" : undefined}
          data-testid="nome"
        />
      </label>
      {faltaNome && <ErroDoCampo id="erro-nome">{t("err_nome")}</ErroDoCampo>}
    </Cartao>
  );
}
