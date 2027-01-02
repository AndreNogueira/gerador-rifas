import { type RefObject, useEffect, useRef, useState } from "react";
import type { Calculo, Campos, PreviaInfo, Sessao } from "./api";
import { api, ErroApi, ErroRede } from "./api";
import { ConviteComentario, jaConvidou } from "./Convite";
import { CartaoAlgarismos, CartaoDestino, CartaoNumeros, CartaoTemplate } from "./cartoes";
import { Donativo } from "./Donativo";
import { ESPERA_PREVIA_MS, guardarBlob, nomeSeguro, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { type Formulario, ligacaoDosCampos, PADRAO } from "./formulario";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { MensagemComprador } from "./MensagemComprador";
import { MeusGuardados } from "./MeusGuardados";
import { Partilhar } from "./Partilhar";
import { Recolhido } from "./Recolhido";
import { useTentarDeNovo } from "./rede";
import { useResultado } from "./resultado";
import { enderecoPublico, galeriaNoEndereco, Ligacao, navegar, useLocalizacao } from "./rota";
import { aCorrer, chaveDaPrevia, useSessao } from "./sessao";

const TOPICO_ALGARISMOS = 3; // posição de «2 Algarismos» na lista do tutorial (core.tutorial.TOPICO_ALGARISMOS)

interface Props {
  campos: Campos;
  calculo: Calculo | null;
  mudar: (c: keyof Campos, v: string) => void;
  repor: Formulario["repor"];
  reiniciar: () => void;
  /** O `DONATIVO_URL` do servidor: vazio = nada de donativo. */
  donativoUrl?: string;
}

/** O ecrã principal: os 4 passos, as ações, o registo e o visor (o mesmo da janela da app Windows). */
export function Gerador({ campos, calculo, mudar, repor, reiniciar, donativoUrl = "" }: Props) {
  const { t } = useI18n();
  const s = useSessao();
  const [expandido, setExpandido] = useState(false);
  const [galeriaAberta, setGaleriaAberta] = useState(false);
  // «Escolher um desenho» na página inicial: lê-se uma vez e sai do endereço, para recarregar a página não voltar a abrir a galeria
  const localizacao = useLocalizacao();
  const [desenhoPedido] = useState(() => galeriaNoEndereco());
  useEffect(() => {
    if (galeriaNoEndereco() && localizacao.startsWith("/criar?")) navegar("/criar", true);
  }, [localizacao]);
  const a_gerar = aCorrer(s.sessao);

  // no telemóvel o resultado aparece fora do ecrã: leva-se lá quem tocou no botão (`resultado.tsx`)
  const { tocou, mostrar, aviso: avisoPronto } = useResultado();
  const visor = useRef<HTMLElement>(null);
  const [previasPedidas, setPreviasPedidas] = useState(0);
  const verPrevia = async () => {
    tocou();
    if (await s.pedirPrevia(campos)) setPreviasPedidas((n) => n + 1);
  };
  const tituloDaPrevia = s.previa?.titulo ?? "";
  // biome-ignore lint/correctness/useExhaustiveDependencies: só quando a pessoa a pediu, nunca quando a página a refaz sozinha
  useEffect(() => {
    if (previasPedidas) mostrar(visor.current, tituloDaPrevia);
  }, [previasPedidas]);

  // «Gerar PDFs» sem nome: o erro fica por baixo do campo, com o foco lá, até a pessoa escrever (cada toque no botão volta a levá-la ao campo)
  const [faltaNome, setFaltaNome] = useState(0);
  const caixaDoNome = useRef<HTMLInputElement>(null);
  useEffect(() => {
    if (faltaNome) caixaDoNome.current?.focus();
  }, [faltaNome]);
  const nomeVazio = !campos.nome.trim();
  useEffect(() => {
    if (!nomeVazio) setFaltaNome(0);
  }, [nomeVazio]);

  // A pré-visualização refaz-se sozinha quando muda algo que altera a página final (o template, os algarismos, o logótipo ou qualquer campo
  // da folha e dos números): ninguém tem de carregar em «Pré-visualizar» para ver como fica. Não corre a gerar nem com outro pedido em curso.
  const { sessao, ocupado, pedirPrevia, previaDe, previa, lista } = s;
  const livre = !!sessao?.pronto && !a_gerar && ocupado === null;
  const chaveCampos = chaveDaPrevia(campos, lista);
  const precisa = !!sessao && (previa === null || chaveCampos !== previaDe); // o que se vê já não é o que se pede
  const [vez] = useTentarDeNovo(s.erroPreviaPassageiro);
  const tentativa = JSON.stringify([
    vez,
    chaveCampos,
    sessao?.sessao,
    sessao?.template,
    sessao?.algarismos,
    sessao?.info,
    sessao?.logotipo,
    previa === null,
  ]);
  const ultimaTentativa = useRef("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: `tentativa` resume os campos e a sessão; `campos` muda de identidade a cada render
  useEffect(() => {
    // o que se vê está em dia: um pedido igual a um já feito (recarregar um modelo com o mesmo nome) volta a contar (#593)
    if (!precisa) ultimaTentativa.current = "";
    if (!livre || !precisa || ultimaTentativa.current === tentativa) return;
    const espera = setTimeout(() => {
      ultimaTentativa.current = tentativa; // se falhar, não se repete até algo mudar (ou, numa falha passageira, até `vez`)
      void pedirPrevia(campos, true);
    }, ESPERA_PREVIA_MS);
    return () => clearTimeout(espera);
  }, [livre, precisa, tentativa, pedirPrevia]);

  return (
    <>
      <div className={`gerador${expandido ? " expandido" : ""}`}>
        {!expandido && (
          <div className="coluna">
            <CartaoTemplate
              sessao={s.sessao}
              ocupado={s.ocupado}
              bloqueado={a_gerar}
              campos={campos}
              calculo={calculo}
              mudar={mudar}
              perdeuFicheiros={s.perdeuFicheiros}
              erroAoAbrir={s.erroAoAbrir}
              aoEscolher={(f) => void s.carregarTemplate(f)}
              aoAlternarGaleria={setGaleriaAberta}
              desenhoPedido={desenhoPedido}
            />
            <CartaoAlgarismos
              sessao={s.sessao}
              ocupado={s.ocupado}
              bloqueado={a_gerar}
              lembrado={s.algarismosLembrados}
              galeriaAberta={galeriaAberta}
              aoEscolher={(f) => void s.carregarAlgarismos(f)}
              aoPedirAjuda={
                <Ligacao para={`/tutorial?p=${TOPICO_ALGARISMOS}`} className="ajuda">
                  {t("c2_ajuda")}
                </Ligacao>
              }
            />
            <CartaoNumeros
              campos={campos}
              calculo={calculo}
              mudar={mudar}
              pronto={!!s.sessao?.pronto}
              temLista={!!s.lista || !!s.sessao?.logotipo}
            />
            <CartaoDestino
              campos={campos}
              mudar={mudar}
              faltaNome={faltaNome > 0 && nomeVazio}
              caixaDoNome={caixaDoNome}
            />
            <Acoes
              campos={campos}
              repor={repor}
              donativoUrl={donativoUrl}
              verPrevia={verPrevia}
              tocou={tocou}
              mostrar={mostrar}
              aoFaltarNome={() => setFaltaNome((n) => n + 1)}
              aoLimpar={async () => {
                if (!(await s.limpar())) return; // se falhou, os campos ficam como estavam
                reiniciar();
                setFaltaNome(0);
              }}
            />
          </div>
        )}
        <Visor
          seccao={visor}
          sessao={s.sessao}
          previa={s.previa}
          erro={s.erroPrevia}
          expandido={expandido}
          aoAlternar={() => {
            setExpandido((e) => !e);
            setGaleriaAberta(false); // a coluna sai do ecrã e volta com a caixa fechada
          }}
        />
      </div>
      {avisoPronto}
      {/* Depois do `.gerador` (nunca antes: o botão «Escolher…» é o elemento do LCP e não se pode empurrar). O servidor já
          manda este texto e estas ligações no HTML estático para quem não corre JavaScript (`seo._corpo_inicio`); sem isto,
          o React substituía-os só pelo formulário. Dos guias «como fazer» só vai a ligação ao índice: quem está aqui já está a
          fazer a rifa, e a lista deles vive na página inicial e em `/como-fazer`. */}
      {!expandido && (
        <div className="pagina inicio-mais" data-testid="inicio-mais">
          <article className="cartao texto-pagina guia">
            <p data-testid="inicio-modelo">{t("web_inicio_modelo")}</p>
            <p className="guia-ligacoes">
              <Ligacao para="/tutorial" className="botao secundario">
                {t("tut_titulo")}
              </Ligacao>
              <Ligacao para="/video" className="botao secundario">
                {t("mi_video")}
              </Ligacao>
              <Ligacao para="/sobre" className="botao secundario">
                {t("mi_sobre")}
              </Ligacao>
              <Ligacao para="/como-fazer" className="botao secundario" data-testid="inicio-guias">
                {t("web_guia_todos")}
              </Ligacao>
            </p>
          </article>
        </div>
      )}
    </>
  );
}

function Acoes({
  campos,
  repor,
  donativoUrl,
  verPrevia,
  tocou,
  mostrar,
  aoFaltarNome,
  aoLimpar,
}: {
  campos: Campos;
  repor: Formulario["repor"];
  donativoUrl: string;
  verPrevia: () => Promise<void>;
  tocou: () => void;
  mostrar: ReturnType<typeof useResultado>["mostrar"];
  aoFaltarNome: () => void;
  aoLimpar: () => Promise<void>;
}) {
  const { t } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const s = useSessao();
  const sessao = s.sessao;
  const a_gerar = aCorrer(sessao);
  const [mostrarMsg, setMostrarMsg] = useState(false);
  const [porBloco, setPorBloco] = useState("10"); // só da folha de entrega: não é um campo do pedido
  /** Pede ao servidor a lista ou a folha de controlo e entrega-a como descarga (nada fica guardado no servidor). */
  /** `modelo`: a chave do texto com o nome do ficheiro na língua do site, com `{nome}` (#534). */
  const exportar = async (pedir: () => Promise<Blob>, extensao: string, modelo = "") => {
    try {
      const base = nomeSeguro(campos.nome) || "rifas";
      const nome = `${modelo ? t(modelo, { nome: base }) : base}.${extensao}`;
      guardarBlob(await pedir(), nome);
    } catch (e) {
      if (e instanceof ErroApi) aviso(e.message, e.tipo);
      else if (e instanceof ErroRede) aviso(t("web_erro_rede"), "erro");
      else throw e;
    }
  };
  /** «Limpar tudo» só pergunta quando há alguma coisa a perder: um ficheiro, um trabalho ou um campo mudado. */
  const limparTudo = async () => {
    const mexido =
      !!(
        sessao?.template.nome ||
        sessao?.algarismos.nome ||
        sessao?.logotipo ||
        s.algarismosLembrados ||
        s.lista
      ) || (Object.keys(PADRAO) as (keyof Campos)[]).some((k) => campos[k] !== PADRAO[k]);
    if (mexido && !(await confirmar(t("web_confirmar_apagar"), t("limpar")))) return;
    await aoLimpar();
  };
  const copiarLigacao = async () => {
    const ligacao = ligacaoDosCampos(campos, enderecoPublico("/criar"));
    try {
      await navigator.clipboard.writeText(ligacao);
      aviso(t("web_ligacao_copiada"), "aviso");
    } catch {
      aviso(ligacao, "aviso"); // sem acesso à área de transferência: mostra-se a ligação para copiar à mão
    }
  };
  const gerar = async () => {
    if (!campos.nome.trim()) return aoFaltarNome(); // o servidor também o verifica
    tocou();
    intervalo.current = [campos.inicio, campos.fim]; // o que se gera: a sugestão do fim fala destes, mesmo que depois se mude (#574)
    if (await s.pedirGerar(campos)) setPedi(true);
  };
  const intervalo = useRef<[string, string] | null>(null);
  // foi esta pessoa que carregou em «Gerar PDFs» (e não uma geração que já vinha a correr): mostra-se-lhe o andamento e, no fim, os ficheiros
  const [pedi, setPedi] = useState(false);
  const barra = useRef<HTMLProgressElement>(null);
  const entregaEl = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!pedi) return;
    if (a_gerar) {
      mostrar(barra.current, "", false);
      return;
    }
    setPedi(false);
    mostrar(entregaEl.current, t("web_ficheiros_gerados"));
  }, [pedi, a_gerar, mostrar, t]);
  const registoEl = useRef<HTMLPreElement>(null);
  const linhas = s.registo.length;
  // o registo desliza para a linha mais recente
  useEffect(() => {
    if (registoEl.current && linhas >= 0) registoEl.current.scrollTop = registoEl.current.scrollHeight;
  }, [linhas]);
  const livre = !!sessao?.pronto && !a_gerar && s.ocupado === null;
  const tr = sessao?.trabalho;
  const progresso = tr?.total ? tr.feitas / tr.total : 0;
  const comLista = s.lista !== null; // os PDFs vêm na resposta: não há trabalho no servidor a acompanhar
  const aFazer = comLista && s.ocupado === "gerar";
  // enquanto o pedido parte (ou o cancelamento), o botão não se desativa: perdia o foco do teclado (#543)
  const aPedir = !a_gerar && s.ocupado === "gerar";
  const aCancelar = a_gerar && tr?.estado === "a_cancelar";
  const entrega = a_gerar ? null : s.entrega;

  return (
    <section className="cartao acoes" aria-label={t("gerar")}>
      <div className="botoes">
        <button
          type="button"
          className="secundario"
          disabled={!livre}
          onClick={() => void verPrevia()}
          data-testid="previa"
        >
          <Icone nome="olho" />
          {t("previa")}
        </button>
        <button
          type="button"
          disabled={!a_gerar && !livre && !aPedir}
          aria-disabled={aPedir || aCancelar || undefined}
          aria-busy={aPedir || undefined}
          onClick={() => {
            if (aPedir || aCancelar) return;
            void (a_gerar ? s.cancelar() : gerar());
          }}
          data-testid="gerar"
        >
          <Icone nome={a_gerar ? "fechar" : "faiscas"} />
          {a_gerar ? t("cancelar") : t("gerar")}
        </button>
        <button
          type="button"
          className="texto"
          disabled={a_gerar || !sessao || s.ocupado !== null}
          onClick={() => void limparTudo()}
          data-testid="limpar"
        >
          <Icone nome="lixo" />
          {t("limpar")}
        </button>
      </div>
      {/* com o botão desativado diz-se porquê, logo por baixo (#572) */}
      {!a_gerar && !sessao?.pronto && (
        <p className="suave dica" data-testid="falta">
          {t(sessao?.template.estado === "ok" ? "web_falta_algarismos" : "web_falta_modelo")}
        </p>
      )}
      {/* a barra só existe a gerar, por baixo dos botões: aparecer não empurra o que a pessoa está a carregar */}
      {a_gerar && (
        <progress ref={barra} value={progresso} max={1} data-testid="progresso" aria-label={t("gerar")} />
      )}
      {aFazer && <progress data-testid="progresso" aria-label={t("gerar")} />}
      <p
        className={`estado cor-${comLista ? "suave" : (tr?.cor ?? "suave")}`}
        data-testid="estado"
        role="status"
      >
        {comLista && !a_gerar ? (aFazer ? t("est_a_gerar") : "") : (tr?.texto ?? "")}
      </p>
      {s.semLigacao && (
        <p role="alert" className="cor-aviso" data-testid="estado-rede">
          {t("web_erro_rede")}
        </p>
      )}
      {entrega && (
        <Entrega
          caixa={entregaEl}
          entrega={entrega}
          verso={campos.verso.trim() !== ""}
          intervalo={intervalo.current ?? [campos.inicio, campos.fim]}
          aoPedirControlo={() =>
            void correr("controlo", () =>
              exportar(() => api.folhaDeControlo(campos), "pdf", "web_fich_controlo"),
            )
          }
        />
      )}
      {entrega && <Donativo url={donativoUrl} variante="cartao" />}
      {entrega && <Partilhar variante="cartao" />}
      {(s.registo.length > 0 || (sessao?.avisos.length ?? 0) > 0) && (
        <pre ref={registoEl} className="registo" data-testid="registo">
          {[...(sessao?.avisos ?? []), ...s.registo].join("\n")}
        </pre>
      )}
      <Recolhido rotulo={t("web_listas_partilha")} abrir={!!entrega} testid="listas-partilha">
        <div className="acoes-mais">
          <div className="acoes-grupo" data-testid="acoes-listas">
            <button
              type="button"
              className="texto"
              {...estado("csv")}
              onClick={() => void correr("csv", () => exportar(() => api.listaCsv(campos), "csv"))}
              data-testid="exportar-csv"
            >
              <Icone nome="descarregar" />
              {t("web_exportar_csv")}
            </button>
            <button
              type="button"
              className="texto"
              {...estado("controlo")}
              onClick={() =>
                void correr("controlo", () =>
                  exportar(() => api.folhaDeControlo(campos), "pdf", "web_fich_controlo"),
                )
              }
              data-testid="exportar-controlo"
            >
              <Icone nome="descarregar" />
              {t("web_folha_controlo")}
            </button>
            <button
              type="button"
              className="texto"
              disabled={!sessao}
              {...estado("ficha")}
              onClick={() =>
                void correr("ficha", () =>
                  exportar(
                    () => api.fichaEncomendaPdf(sessao?.sessao ?? "", campos),
                    "pdf",
                    "web_fich_ficha",
                  ),
                )
              }
              data-testid="exportar-ficha"
            >
              <Icone nome="descarregar" />
              {t("web_ficha_descarregar")}
            </button>
          </div>
          <div className="entrega-blocos">
            <label>
              {t("web_entrega_por_bloco")}
              <input
                value={porBloco}
                onChange={(e) => setPorBloco(e.target.value)}
                inputMode="numeric"
                maxLength={6}
                data-testid="por-bloco"
              />
            </label>
            <button
              type="button"
              className="texto"
              {...estado("entrega")}
              onClick={() =>
                void correr("entrega", () =>
                  exportar(() => api.folhaDeEntrega(campos, porBloco), "pdf", "web_fich_entrega"),
                )
              }
              data-testid="exportar-entrega"
            >
              <Icone nome="descarregar" />
              {t("web_folha_entrega")}
            </button>
          </div>
          <div className="acoes-grupo" data-testid="acoes-partilhar">
            <button
              type="button"
              className="texto"
              onClick={() => void copiarLigacao()}
              data-testid="copiar-ligacao"
            >
              <Icone nome="ligacao" />
              {t("web_copiar_ligacao")}
            </button>
            <button
              type="button"
              className="texto"
              onClick={() => setMostrarMsg((v) => !v)}
              data-testid="abrir-mensagem-comprador"
            >
              <Icone nome="whatsapp" />
              {t("web_msg_comprador_botao")}
            </button>
            <MeusGuardados campos={campos} repor={repor} />
          </div>
          {mostrarMsg && <MensagemComprador nomeDaRifa={campos.nome} />}
        </div>
      </Recolhido>
    </section>
  );
}

function Entrega({
  entrega,
  caixa,
  verso,
  intervalo: [de, ate],
  aoPedirControlo,
}: {
  entrega: NonNullable<Sessao["trabalho"]["entrega"]>;
  /** «De» e «Até» do que se gerou: para a ligação do sorteio (#574). */
  intervalo: [string, string];
  aoPedirControlo: () => void;
  /** Há texto no verso: diz-se também para que lado se vira a folha. */
  verso: boolean;
  caixa: RefObject<HTMLDivElement | null>;
}) {
  const [convidar, setConvidar] = useState(false);
  const { t } = useI18n();
  return (
    // biome-ignore lint/a11y/useSemanticElements: um grupo com nome (recebe o foco quando os ficheiros ficam prontos); não é um <fieldset>
    <div className="entrega" ref={caixa} tabIndex={-1} role="group" aria-labelledby="titulo-entrega">
      <h3 id="titulo-entrega">{t("web_ficheiros_gerados")}</h3>
      <ul>
        {entrega.ficheiros.map((f) => (
          <li key={f}>{f}</li>
        ))}
        {entrega.total > entrega.ficheiros.length && <li>… (+{entrega.total - entrega.ficheiros.length})</li>}
      </ul>
      <a
        className="botao"
        href={entrega.url}
        download={entrega.nome}
        data-testid="descarregar"
        onClick={() => {
          if (!jaConvidou()) setConvidar(true); // um convite a deixar um comentário, uma só vez por aparelho e só depois de descarregar
        }}
      >
        <Icone nome="descarregar" />
        {t("web_descarregar")} — {entrega.nome}
      </a>
      <p className="dica" data-testid="imprimir-100">
        {t("web_imprimir_100")}
      </p>
      {verso && (
        <p className="dica" data-testid="imprimir-verso">
          {t("web_verso_imprimir")}
        </p>
      )}
      {/* o que vem depois de imprimir: vender e sortear (#574). Ligações, para «Descarregar» continuar em destaque */}
      <p className="dica a-seguir" data-testid="a-seguir">
        {t("web_a_seguir")}:{" "}
        <button type="button" className="texto" onClick={aoPedirControlo} data-testid="a-seguir-controlo">
          {t("web_folha_controlo")}
        </button>
        {" · "}
        <Ligacao
          para={
            /^\d+$/.test(de.trim()) && /^\d+$/.test(ate.trim())
              ? `/sorteio?de=${de.trim()}&ate=${ate.trim()}`
              : "/sorteio"
          }
          data-testid="a-seguir-sorteio"
        >
          {t("web_sorteio")}
        </Ligacao>
      </p>
      {convidar && <ConviteComentario />}
    </div>
  );
}

/** `navigator.pdfViewerEnabled` é false onde o browser não mostra PDFs dentro de uma página (p.ex. o Chrome do Android). */
function sem_visor_de_pdf(): boolean {
  return typeof navigator !== "undefined" && navigator.pdfViewerEnabled === false;
}

function Visor({
  seccao,
  sessao,
  previa,
  erro,
  expandido,
  aoAlternar,
}: {
  seccao: RefObject<HTMLElement | null>;
  sessao: Sessao | null;
  previa: PreviaInfo | null;
  erro: string;
  expandido: boolean;
  aoAlternar: () => void;
}) {
  const { t } = useI18n();
  // a pré-visualização se já a há; senão o template que se carregou; senão nada
  const url = previa?.url ?? (sessao?.tem_modelo ? sessao.modelo_url : "");
  const titulo = previa ? previa.titulo : sessao?.tem_modelo ? t("template_titulo") : t("previa_titulo");
  return (
    <section className="visor" aria-label={titulo} ref={seccao} tabIndex={-1}>
      <div className="visor-topo">
        <h2>
          <Icone nome="olho" tamanho={22} />
          <span data-testid="titulo-visor">{titulo}</span>
        </h2>
        <div className="botoes">
          <button type="button" className="texto" onClick={aoAlternar} data-testid="expandir">
            <Icone nome={expandido ? "reduzir" : "expandir"} tamanho={18} />
            {t(expandido ? "mi_reduzir" : "mi_expandir")}
          </button>
          {url && (
            <a href={url} target="_blank" rel="noreferrer" data-testid="nova-janela">
              <Icone nome="externo" tamanho={16} />
              {t("web_nova_janela")}
            </a>
          )}
        </div>
      </div>
      {erro && (
        <p role="alert" className="cor-aviso" data-testid="previa-erro">
          {erro}
        </p>
      )}
      {!erro && previa?.aviso && (
        <p role="status" className="suave" data-testid="previa-aviso">
          {previa.aviso}
        </p>
      )}
      {url ? (
        sem_visor_de_pdf() || url.startsWith("blob:") ? (
          // com uma lista de textos (#507) a pré-visualização já é uma imagem, que só esta página tem
          // browsers sem visor de PDF (Chrome do Android): uma imagem da 1.ª página; «Abrir noutra janela» continua a abrir o PDF
          <img
            key={url}
            className="pdf-imagem"
            src={url.replace(".pdf", ".png")}
            alt={titulo}
            data-testid="visor"
            width={595}
            height={842}
          />
        ) : (
          <iframe key={url} className="pdf" src={`${url}#view=FitH`} title={titulo} data-testid="visor" />
        )
      ) : (
        <div className="vazio">
          <Icone nome="bilhete" tamanho={64} strokeWidth={1.5} />
          <p className="suave">{t("previa_vazio")}</p>
        </div>
      )}
    </section>
  );
}
