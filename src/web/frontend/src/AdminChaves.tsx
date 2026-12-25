import { type FormEvent, useCallback, useEffect, useState } from "react";
import {
  adminApi,
  type ChaveApi,
  NaoAutenticado,
  type PedidoAprovado,
  type PedidoChaveApi,
} from "./admin-api";
import { useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";

/*
 * Chaves da API pública v1 (`/api/v1`, `docs/API.md`): criar e revogar chaves à mão, e decidir os pedidos públicos de
 * self-service (`POST /api/v1/signup`, B12.1). Aprovar não mostra a chave: quem a pediu levanta-a com o código que
 * recebeu (`POST /api/v1/signup/claim`), e só aí é criada. A chave em claro só aparece aqui ao criar à mão (ou ao
 * aprovar um pedido antigo, sem código), uma vez; nunca se guarda. Texto só em português (painel do dono).
 */
export function AdminChaves({ leitura, aoSairDaSessao }: { leitura: boolean; aoSairDaSessao: () => void }) {
  const [chaves, setChaves] = useState<ChaveApi[] | null>(null);
  const [pedidos, setPedidos] = useState<PedidoChaveApi[] | null>(null);
  const [falha, setFalha] = useState(false);
  const [nova, setNova] = useState<PedidoAprovado | null>(null);
  const [nome, setNome] = useState("");
  const [quota, setQuota] = useState("100000");
  const [erro, setErro] = useState("");
  const { confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();

  const carregar = useCallback(async () => {
    try {
      const [c, p] = await Promise.all([adminApi.chaves(), adminApi.pedidosChave()]);
      setChaves(c);
      setPedidos(p);
      setFalha(false);
    } catch (e) {
      if (e instanceof NaoAutenticado) aoSairDaSessao();
      else setFalha(true);
    }
  }, [aoSairDaSessao]);

  useEffect(() => {
    void carregar();
  }, [carregar]);

  async function criar(ev: FormEvent) {
    ev.preventDefault();
    setErro("");
    await correr("criar", async () => {
      try {
        setNova({ ...(await adminApi.chaveCriar(nome.trim(), Number(quota) || 1)), por_levantar: false });
        setNome("");
        void carregar();
      } catch (e) {
        setErro(e instanceof Error ? e.message : "Não foi possível criar a chave.");
      }
    });
  }

  async function revogar(id: string, nomeDaChave: string) {
    const pergunta = `Revogar a chave de «${nomeDaChave}»? Quem a usa deixa de poder usar a API.`;
    if (!(await confirmar(pergunta, "Revogar"))) return;
    try {
      await adminApi.chaveRevogar(id);
      void carregar();
    } catch (e) {
      setErro(e instanceof Error ? e.message : "Não foi possível revogar.");
    }
  }

  async function aprovar(id: string, quotaDia: number) {
    setErro("");
    try {
      setNova(await adminApi.pedidoChaveAprovar(id, quotaDia || 1));
    } catch (e) {
      setErro(e instanceof Error ? e.message : "Não foi possível aprovar.");
    }
    await carregar();
  }

  async function recusar(id: string) {
    setErro("");
    try {
      await adminApi.pedidoChaveRecusar(id);
    } catch (e) {
      setErro(e instanceof Error ? e.message : "Não foi possível recusar.");
    }
    await carregar();
  }

  return (
    <section className="cartao admin-seccao" aria-labelledby="chaves-t" data-testid="admin-chaves">
      <h2 id="chaves-t">Chaves da API pública (v1)</h2>
      <p className="explica">
        Quem automatiza com a API pública (<code>/api/v1</code>, ver <code>docs/API.md</code>) precisa de uma
        chave <code>X-API-Key</code>. Criam-se aqui à mão, ou aprova-se um pedido público (
        <code>POST /api/v1/signup</code>, sem registo nenhum do lado de quem pede). Uma chave criada à mão só
        aparece uma vez: guarde-a e entregue-a. Num pedido aprovado não há nada a entregar: quem pediu levanta
        a chave com o código que recebeu, e só nessa altura ela aparece em «Chaves ativas».
      </p>
      {falha && (
        <p role="alert" className="cor-aviso">
          Não foi possível carregar as chaves.
        </p>
      )}
      {erro && (
        <p role="alert" className="cor-aviso" data-testid="admin-chaves-erro">
          {erro}
        </p>
      )}
      {nova?.por_levantar && (
        <p role="status" data-testid="admin-chaves-aprovado">
          Pedido de <b>{nova.nome}</b> aprovado ({nova.quota_dia.toLocaleString("pt-PT")} números/dia). Quem o
          fez levanta a chave com o código que recebeu ao pedir.
        </p>
      )}
      {nova && !nova.por_levantar && (
        <p role="status" data-testid="admin-chaves-nova">
          Chave de <b>{nova.nome}</b> ({nova.prefixo}…, {nova.quota_dia.toLocaleString("pt-PT")} números/dia):{" "}
          <code>{nova.chave}</code> — só aparece aqui, uma vez.{" "}
          <button type="button" onClick={() => setNova(null)}>
            Ocultar
          </button>
        </p>
      )}

      {pedidos && pedidos.length > 0 && (
        <>
          <h3>Pedidos por decidir</h3>
          <ul className="resumo-series" data-testid="admin-chaves-pedidos">
            {pedidos.map((p) => (
              <PedidoLinha
                key={p.id}
                pedido={p}
                leitura={leitura}
                aoAprovar={(q) => aprovar(p.id, q)}
                aoRecusar={() => recusar(p.id)}
              />
            ))}
          </ul>
        </>
      )}

      <h3>Chaves ativas</h3>
      {!chaves && !falha && <p aria-busy="true">…</p>}
      {chaves && chaves.length === 0 && <p>Nenhuma chave criada ainda.</p>}
      {chaves && chaves.length > 0 && (
        <ul className="resumo-series" data-testid="admin-chaves-lista">
          {chaves.map((c) => (
            <li key={c.id}>
              <b>{c.nome}</b> ({c.prefixo}…) — {c.usados_hoje.toLocaleString("pt-PT")} de{" "}
              {c.quota_dia.toLocaleString("pt-PT")} números hoje, {c.lotes_hoje} lote(s)
              {!leitura && (
                <>
                  {" "}
                  <button
                    type="button"
                    onClick={() => void revogar(c.id, c.nome)}
                    data-testid={`admin-chaves-revogar-${c.id}`}
                  >
                    Revogar
                  </button>
                </>
              )}
            </li>
          ))}
        </ul>
      )}

      {!leitura && (
        <form onSubmit={criar} data-testid="admin-chaves-criar">
          <h3>Criar chave à mão</h3>
          <label htmlFor="chaves-nome">Nome (associação, gráfica…)</label>
          <input
            id="chaves-nome"
            value={nome}
            onChange={(e) => setNome(e.target.value)}
            maxLength={60}
            required
          />
          <label htmlFor="chaves-quota">Quota de números por dia</label>
          <input
            id="chaves-quota"
            type="number"
            min={1}
            value={quota}
            onChange={(e) => setQuota(e.target.value)}
          />
          <button type="submit" {...estado("criar")}>
            Criar
          </button>
        </form>
      )}
    </section>
  );
}

function PedidoLinha({
  pedido,
  leitura,
  aoAprovar,
  aoRecusar,
}: {
  pedido: PedidoChaveApi;
  leitura: boolean;
  aoAprovar: (quotaDia: number) => Promise<void>;
  aoRecusar: () => Promise<void>;
}) {
  const [quota, setQuota] = useState("2000");
  const [aDecidir, setADecidir] = useState(false);

  /** Os dois botões ficam desligados até haver resposta: um duplo clique não decide duas vezes. */
  async function decidir(acao: () => Promise<void>) {
    setADecidir(true);
    await acao();
    setADecidir(false);
  }

  return (
    <li>
      <b>{pedido.nome}</b> — {new Date(pedido.criado * 1000).toLocaleString("pt-PT")}
      {!leitura && (
        <>
          {" "}
          <input
            type="number"
            min={1}
            aria-label={`Quota diária para ${pedido.nome}`}
            value={quota}
            onChange={(e) => setQuota(e.target.value)}
            style={{ width: "6em" }}
          />{" "}
          <button
            type="button"
            disabled={aDecidir}
            onClick={() => void decidir(() => aoAprovar(Number(quota) || 1))}
            data-testid={`admin-chaves-aprovar-${pedido.id}`}
          >
            Aprovar
          </button>{" "}
          <button
            type="button"
            disabled={aDecidir}
            onClick={() => void decidir(aoRecusar)}
            data-testid={`admin-chaves-recusar-${pedido.id}`}
          >
            Recusar
          </button>
        </>
      )}
    </li>
  );
}
