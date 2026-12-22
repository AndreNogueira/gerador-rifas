// «Os meus guardados» (docs/PLANO_GUARDADOS.md): guardar e repor o template, os algarismos e as opções entre
// sessões, com nome, sem contas. Tudo fica no browser (guardados.ts, IndexedDB); o código do servidor (secção 7
// do plano) leva só as opções para outro aparelho - nunca ficheiros - e precisa de se voltar a carregar o
// template e os algarismos lá.
//
// Os textos aqui ainda são fixos em português (nunca `t()` com uma chave nova): `tests/test_web_api.py::
// test_o_frontend_so_usa_chaves_que_existem_em_todas_as_linguas` exige que toda a chave usada em `*.tsx` já
// exista nas 22 línguas, e essas traduções ficam de propósito para o PR final (docs/PLANO_GUARDADOS.md §10) -
// mesmo precedente do `AdminComentarios.tsx` (painel só em português) e de `rotas_guardados.py` no servidor.
import { useEffect, useRef, useState } from "react";
import type { Campos } from "./api";
import { api, ErroApi, ErroRede } from "./api";
import { useDialogos } from "./dialogos";
import * as guardados from "./guardados";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { useSessao } from "./sessao";

/** Aplica cada opção do guardado ao formulário, campo a campo (`mudar` só aceita um de cada vez). */
function aplicarOpcoes(o: guardados.OpcoesGuardado, mudar: (c: keyof Campos, v: string) => void) {
  const c = guardados.camposDasOpcoes(o, {} as Campos); // {} como base: `c` só fica com os campos que o guardado define
  for (const chave of Object.keys(c) as (keyof Campos)[]) mudar(chave, c[chave]);
}

export function MeusGuardados({
  campos,
  mudar,
}: {
  campos: Campos;
  mudar: (c: keyof Campos, v: string) => void;
}) {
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
    e instanceof ErroApi ? e.message : e instanceof ErroRede ? t("web_erro_rede") : String(e);

  const guardarComoNovo = async () => {
    const nome = await perguntar(
      "Dê um nome a este guardado (ex.: «Rifa de Natal»).",
      "Guardar",
      campos.nome,
      guardados.MAX_NOME,
    );
    if (nome === null) return;
    const existentes = await guardados.listar();
    if (
      existentes.some((g) => g.nome === nome.trim()) &&
      !(await confirmar(`Já há um guardado chamado «${nome.trim()}». Substituir?`, "Substituir"))
    )
      return;
    const resultado = await guardados.guardar(
      nome,
      guardados.opcoesDosCampos(campos),
      s.ficheiroTemplateAtual(),
      s.ficheiroAlgarismosAtual(),
    );
    if (resultado === "nome_invalido")
      aviso(`O nome não pode estar vazio nem ter mais de ${guardados.MAX_NOME} carateres.`, "aviso");
    else if (resultado === "limite")
      aviso(`Já tem ${guardados.MAX_GUARDADOS} guardados. Apague um antes de criar outro.`, "aviso");
    else if (resultado === "indisponivel") aviso("Não foi possível guardar neste browser.", "erro");
    else aviso("Guardado.", "aviso");
  };

  const usar = async (nome: string) => {
    const g = await guardados.obter(nome);
    if (!g) return;
    aplicarOpcoes(g.opcoes, mudar);
    if (g.template) await s.carregarTemplate(g.template);
    if (g.algarismos) await s.carregarAlgarismos(g.algarismos);
    if (!g.template && !g.algarismos)
      aviso(
        "Este guardado não tinha template nem algarismos à parte das opções: escolha-os de novo.",
        "aviso",
      );
    fechar();
  };

  const apagar = async (nome: string) => {
    if (!(await confirmar(`Apagar «${nome}»? Isto não se pode desfazer.`, "Apagar"))) return;
    await guardados.apagar(nome);
    await atualizarLista();
  };

  const verCodigo = async (nome: string) => {
    const g = await guardados.obter(nome);
    if (!g) return;
    try {
      const { codigo } = await api.criarCodigoGuardado({ nome, ...g.opcoes });
      aviso(
        `O seu código: ${codigo}. Ainda precisa de voltar a carregar o template e os algarismos no outro aparelho.`,
        "aviso",
      );
    } catch (e) {
      aviso(erroDe(e), "erro");
    }
  };

  const usarCodigo = async () => {
    const codigo = codigoColado.trim();
    if (!codigo) return;
    try {
      const { nome, opcoes } = await api.obterCodigoGuardado(codigo);
      aplicarOpcoes(opcoes as unknown as guardados.OpcoesGuardado, mudar);
      setCodigoColado("");
      aviso(`Opções de «${nome}» repostas. Ainda precisa de carregar o template e os algarismos.`, "aviso");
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
        Guardar para a próxima vez
      </button>
      <button type="button" className="texto" onClick={() => void abrir()} data-testid="guardados-abrir">
        <Icone nome="livro" />
        Os meus guardados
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
            <h3 id="guardados-titulo">Os meus guardados</h3>
            {lista.length === 0 && <p>Ainda não guardou nada.</p>}
            <ul className="guardados-lista">
              {lista.map((g) => (
                <li key={g.nome}>
                  <span className="guardados-nome">{g.nome}</span>
                  <button
                    type="button"
                    onClick={() => void usar(g.nome)}
                    data-testid={`guardados-usar-${g.nome}`}
                  >
                    Usar
                  </button>
                  <button
                    type="button"
                    className="secundario"
                    onClick={() => void verCodigo(g.nome)}
                    data-testid={`guardados-codigo-${g.nome}`}
                  >
                    <Icone nome="ligacao" />
                    Ver código
                  </button>
                  <button
                    type="button"
                    className="texto"
                    onClick={() => void apagar(g.nome)}
                    data-testid={`guardados-apagar-${g.nome}`}
                  >
                    <Icone nome="lixo" />
                    Apagar
                  </button>
                </li>
              ))}
            </ul>
            <div className="guardados-codigo">
              <label htmlFor="guardados-codigo-colar">Cole aqui um código de outro aparelho</label>
              <input
                id="guardados-codigo-colar"
                type="text"
                value={codigoColado}
                onChange={(e) => setCodigoColado(e.currentTarget.value)}
                data-testid="guardados-codigo-colar"
              />
              <button type="button" onClick={() => void usarCodigo()} data-testid="guardados-codigo-usar">
                Usar código
              </button>
            </div>
            <button type="button" className="secundario" onClick={fechar} data-testid="guardados-fechar">
              Fechar
            </button>
          </div>
        )}
      </dialog>
    </>
  );
}
