// «Os meus guardados» (docs/PLANO_GUARDADOS.md): guardar e repor o template, os algarismos e as opções entre
// sessões, com nome, sem contas. Tudo fica no browser (guardados.ts, IndexedDB); o código do servidor (secção 7
// do plano) leva só as opções para outro aparelho - nunca ficheiros - e precisa de se voltar a carregar o
// template e os algarismos lá.
import { useEffect, useRef, useState } from "react";
import type { Campos, Sessao } from "./api";
import { api, ErroApi, ErroRede } from "./api";
import { useDialogos } from "./dialogos";
import type { Formulario } from "./formulario";
import * as guardados from "./guardados";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { textoDoErro } from "./rede";
import { useSessao } from "./sessao";

export function MeusGuardados({ campos, repor }: { campos: Campos; repor: Formulario["repor"] }) {
  const { t } = useI18n();
  const { aviso, confirmar, perguntar } = useDialogos();
  const s = useSessao();
  const [aberto, setAberto] = useState(false);
  const [lista, setLista] = useState<guardados.InfoGuardado[]>([]);
  const [codigoColado, setCodigoColado] = useState("");
  const el = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const d = el.current;
    if (!d) return;
    if (aberto && !d.open) {
      if (typeof d.showModal === "function") d.showModal();
      else d.setAttribute("open", "");
    }
    if (!aberto && d.open) d.close?.();
  }, [aberto]);

  const atualizarLista = async () => setLista(await guardados.listar());

  const abrir = async () => {
    await atualizarLista();
    setAberto(true);
  };
  const fechar = () => setAberto(false);

  const erroDe = (e: unknown) =>
    e instanceof ErroApi || e instanceof ErroRede ? textoDoErro(e, t) : String(e);

  const guardarComoNovo = async () => {
    const nome = await perguntar(
      t("web_guardados_pedir_nome"),
      t("web_guardados_guardar"),
      campos.nome,
      guardados.MAX_NOME,
    );
    if (nome === null) return;
    const existentes = await guardados.listar();
    if (
      existentes.some((g) => g.nome === nome.trim()) &&
      !(await confirmar(
        t("web_guardados_confirmar_substituir", { nome: nome.trim() }),
        t("web_guardados_substituir"),
      ))
    )
      return;
    const ficheiros = await s.ficheirosDaSessao();
    if (!ficheiros) return; // já se disse porquê: antes não guardar nada do que guardar sem o template
    const resultado = await guardados.guardar(
      nome,
      guardados.opcoesDosCampos(campos),
      ficheiros.template,
      ficheiros.algarismos,
    );
    if (resultado === "nome_invalido") aviso(t("err_guardado_nome", { max: guardados.MAX_NOME }), "aviso");
    else if (resultado === "limite")
      aviso(t("err_guardado_limite", { max: guardados.MAX_GUARDADOS }), "aviso");
    else if (resultado === "indisponivel") aviso(t("web_guardados_indisponivel"), "erro");
    else aviso(t("web_guardados_guardado"), "aviso");
  };

  const usar = async (nome: string) => {
    const g = await guardados.obter(nome);
    if (!g) return;
    const { opcoes, template, algarismos } = g;
    // primeiro os ficheiros e só depois as opções: um template novo traz a sua quantidade de algarismos e a folha por omissão
    const acabar = (sessao: Sessao | null) => {
      repor(guardados.camposDasOpcoes(opcoes), sessao);
      if (!template && !algarismos) aviso(t("web_guardados_sem_ficheiros"), "aviso");
      else if (!template) aviso(t("c1_vazio"), "aviso");
      else if (!algarismos) aviso(t("c2_precisa").replace("✖ ", ""), "aviso");
      fechar();
    };
    if (template || algarismos) await s.reporFicheiros({ template, algarismos }, acabar);
    else acabar(s.sessao);
  };

  const apagar = async (nome: string) => {
    if (!(await confirmar(t("web_guardados_confirmar_apagar", { nome }), t("web_guardados_apagar")))) return;
    await guardados.apagar(nome);
    await atualizarLista();
  };

  const verCodigo = async (nome: string) => {
    const g = await guardados.obter(nome);
    if (!g) return;
    try {
      const { codigo } = await api.criarCodigoGuardado({ nome, ...guardados.opcoesDoCodigo(g.opcoes) });
      aviso(t("web_guardados_codigo_gerado", { codigo }), "aviso");
    } catch (e) {
      aviso(erroDe(e), "erro");
    }
  };

  const usarCodigo = async () => {
    const codigo = codigoColado.trim();
    if (!codigo) return;
    try {
      const { nome, opcoes } = await api.obterCodigoGuardado(codigo);
      repor(guardados.camposDasOpcoes(opcoes as unknown as guardados.OpcoesGuardado), s.sessao);
      setCodigoColado("");
      aviso(t("web_guardados_codigo_usado", { nome }), "aviso");
      fechar();
    } catch (e) {
      aviso(erroDe(e), "erro");
    }
  };

  return (
    <>
      <button
        type="button"
        className="texto"
        onClick={() => void guardarComoNovo()}
        data-testid="guardados-guardar"
      >
        <Icone nome="carregar" />
        {t("web_guardados_guardar")}
      </button>
      <button type="button" className="texto" onClick={() => void abrir()} data-testid="guardados-abrir">
        <Icone nome="livro" />
        {t("web_guardados_titulo")}
      </button>
      <dialog
        ref={el}
        className="dialogo guardados"
        data-testid="guardados-dialogo"
        aria-labelledby="guardados-titulo"
        onClose={fechar}
        onCancel={(e) => {
          e.preventDefault();
          fechar();
        }}
      >
        {aberto && (
          <div>
            <h3 id="guardados-titulo">{t("web_guardados_titulo")}</h3>
            {lista.length === 0 && <p>{t("web_guardados_vazio")}</p>}
            <ul className="guardados-lista">
              {lista.map((g) => (
                <li key={g.nome}>
                  <span className="guardados-nome">{g.nome}</span>
                  <button
                    type="button"
                    onClick={() => void usar(g.nome)}
                    data-testid={`guardados-usar-${g.nome}`}
                  >
                    {t("web_guardados_usar")}
                  </button>
                  <button
                    type="button"
                    className="secundario"
                    onClick={() => void verCodigo(g.nome)}
                    data-testid={`guardados-codigo-${g.nome}`}
                  >
                    <Icone nome="ligacao" />
                    {t("web_guardados_ver_codigo")}
                  </button>
                  <button
                    type="button"
                    className="texto"
                    onClick={() => void apagar(g.nome)}
                    data-testid={`guardados-apagar-${g.nome}`}
                  >
                    <Icone nome="lixo" />
                    {t("web_guardados_apagar")}
                  </button>
                </li>
              ))}
            </ul>
            <div className="guardados-codigo">
              <label htmlFor="guardados-codigo-colar">{t("web_guardados_colar_codigo")}</label>
              <input
                id="guardados-codigo-colar"
                type="text"
                value={codigoColado}
                onChange={(e) => setCodigoColado(e.currentTarget.value)}
                data-testid="guardados-codigo-colar"
              />
              <button type="button" onClick={() => void usarCodigo()} data-testid="guardados-codigo-usar">
                {t("web_guardados_usar_codigo")}
              </button>
            </div>
            <button type="button" className="secundario" onClick={fechar} data-testid="guardados-fechar">
              {t("web_guardados_fechar")}
            </button>
          </div>
        )}
      </dialog>
    </>
  );
}
