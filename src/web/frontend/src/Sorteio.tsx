import { useEffect, useRef, useState } from "react";
import { api } from "./api";
import { guardarBlob } from "./descarga";
import { useDialogos } from "./dialogos";
import { DESENHOS } from "./Galeria";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";
import { SeletorDesenho } from "./SeletorDesenho";
import {
  lerExcluir,
  MAX_NUMEROS,
  MAX_PREMIOS,
  MAX_QUANTOS,
  MAX_SEMENTE,
  sortear,
  sortearPremios,
} from "./sorteador";

interface Campos {
  de: string;
  ate: string;
  n: string;
  s: string;
  x: string;
}

function lerPesquisa(pesquisa: string): Partial<Campos> & { premios?: string[] } {
  const p = new URLSearchParams(pesquisa);
  const saida: Partial<Campos> & { premios?: string[] } = {};
  for (const k of ["de", "ate", "n"] as const) {
    const v = p.get(k);
    if (v && /^\d{1,9}$/.test(v)) saida[k] = v;
  }
  const s = p.get("s");
  if (s && s.length <= MAX_SEMENTE) saida.s = s;
  const x = p.get("x");
  if (x && /^[0-9 ,-]{1,300}$/.test(x)) saida.x = x;
  // B11.5: varios premios independentes, cada um com a sua semente (um "p" por premio, pela ordem)
  const premios = p
    .getAll("p")
    .filter((v) => v && v.length <= MAX_SEMENTE)
    .slice(0, MAX_PREMIOS);
  if (premios.length) saida.premios = premios;
  return saida;
}

/** O endereço que repete este sorteio: quem o abrir vê os mesmos números. */
export function ligacaoDoSorteio(c: Campos, base: string): string {
  const p = new URLSearchParams({ de: c.de, ate: c.ate, n: c.n, s: c.s.trim() });
  if (c.x.trim()) p.set("x", c.x.trim());
  return `${base}?${p.toString()}`;
}

/** O endereço que repete os vários prémios independentes (B11.5): de/ate/x partilhados, um "p" por semente. */
export function ligacaoDoSorteioPremios(
  de: string,
  ate: string,
  x: string,
  sementes: string[],
  base: string,
): string {
  const p = new URLSearchParams({ de, ate });
  if (x.trim()) p.set("x", x.trim());
  for (const s of sementes) p.append("p", s.trim());
  return `${base}?${p.toString()}`;
}

/**
 * Sorteio verificável (M7): o resultado só depende dos números, de quantos se sorteiam, dos números saltados e da semente pública;
 * qualquer pessoa repete o sorteio com a ligação. O sorteio em si faz-se todo no browser, sem nada ir ao servidor; só o cartão do
 * vencedor (B11.4, opcional, depois de haver resultado) pede ao servidor o PDF já pronto, com o QR de verificação se houver evento.
 */
export function Sorteio({ qr }: { qr: boolean }) {
  const { t } = useI18n();
  const { aviso } = useDialogos();
  const inicial = useRef(lerPesquisa(window.location.search));
  const [c, setC] = useState<Campos>({
    de: inicial.current.de ?? "1",
    ate: inicial.current.ate ?? "100",
    n: inicial.current.n ?? "1",
    s: inicial.current.s ?? "",
    x: inicial.current.x ?? "",
  });
  const [resultado, setResultado] = useState<number[] | null>(null);
  const [erro, setErro] = useState("");

  // B11.5: varios premios independentes (1.o, 2.o, 3.o premio...), cada um com a sua propria semente, em vez de
  // todos saidos de uma so semente; sobre o mesmo lote (de/ate/x). Partilha o resto da pagina com o modo normal
  // (resultado, ler em voz alta, cartao do vencedor): so muda como `resultado` e calculado.
  const [modoPremios, setModoPremios] = useState(Boolean(inicial.current.premios));
  const [sementesPremios, setSementesPremios] = useState<string[]>(inicial.current.premios ?? [""]);

  // B11.4: o cartao do vencedor (premio + numero sorteado + QR opcional), pedido ao servidor so quando se carrega em descarregar
  const [premio, setPremio] = useState("");
  const [evento, setEvento] = useState("");
  const [desenhoCartao, setDesenhoCartao] = useState<string>(DESENHOS[0].id);
  const [numeroEscolhido, setNumeroEscolhido] = useState<number | null>(null);
  const [erroCartao, setErroCartao] = useState("");

  const executar = (campos: Campos) => {
    setErro("");
    setResultado(null);
    setErroCartao("");
    const excluir = lerExcluir(campos.x);
    if (excluir === null) return setErro(t("err_saltar"));
    if (!campos.s.trim() || campos.s.trim().length > MAX_SEMENTE)
      return setErro(t("web_sorteio_erro_semente", { max: MAX_SEMENTE }));
    const r = sortear(Number(campos.de), Number(campos.ate), Number(campos.n), campos.s, excluir);
    if (r === null)
      return setErro(
        t("web_sorteio_erro_numeros", { max: MAX_NUMEROS.toLocaleString("pt-PT"), quantos: MAX_QUANTOS }),
      );
    setResultado(r);
    setNumeroEscolhido(r[0] ?? null);
    window.history.replaceState(null, "", ligacaoDoSorteio(campos, window.location.pathname));
  };

  const executarPremios = (de: string, ate: string, x: string, sementes: string[]) => {
    setErro("");
    setResultado(null);
    setErroCartao("");
    const excluir = lerExcluir(x);
    if (excluir === null) return setErro(t("err_saltar"));
    const lista = sementes.map((s) => s.trim());
    if (lista.length < 1 || lista.length > MAX_PREMIOS || lista.some((s) => !s || s.length > MAX_SEMENTE))
      return setErro(t("web_sorteio_premio_vazio", { max: MAX_PREMIOS }));
    const r = sortearPremios(Number(de), Number(ate), lista, excluir);
    if (r === null)
      return setErro(
        t("web_sorteio_erro_numeros", { max: MAX_NUMEROS.toLocaleString("pt-PT"), quantos: MAX_QUANTOS }),
      );
    setResultado(r);
    setNumeroEscolhido(r[0] ?? null);
    window.history.replaceState(
      null,
      "",
      ligacaoDoSorteioPremios(de, ate, x, lista, window.location.pathname),
    );
  };

  // uma ligação partilhada com tudo preenchido repete logo o sorteio
  // biome-ignore lint/correctness/useExhaustiveDependencies: só ao abrir a página
  useEffect(() => {
    const i = inicial.current;
    if (i.premios) executarPremios(i.de ?? c.de, i.ate ?? c.ate, i.x ?? "", i.premios);
    else if (i.de && i.ate && i.n && i.s) executar({ de: i.de, ate: i.ate, n: i.n, s: i.s, x: i.x ?? "" });
  }, []);

  const mudarSementePremio = (i: number, v: string) =>
    setSementesPremios((lista) => lista.map((s, j) => (j === i ? v : s)));
  const removerPremio = (i: number) => setSementesPremios((lista) => lista.filter((_, j) => j !== i));
  const acrescentarPremio = () => setSementesPremios((lista) => [...lista, ""]);

  const mudar = (k: keyof Campos, v: string) => setC((x) => ({ ...x, [k]: v }));

  const usarDrand = async () => {
    try {
      const r = await fetch("https://api.drand.sh/public/latest");
      const d = (await r.json()) as { round?: number; randomness?: string };
      if (!r.ok || typeof d.round !== "number" || typeof d.randomness !== "string")
        throw new Error("resposta inesperada");
      mudar("s", `drand:${d.round}:${d.randomness}`);
    } catch {
      aviso(t("web_sorteio_drand_erro"), "aviso");
    }
  };

  const copiar = async () => {
    const base = `${window.location.origin}${window.location.pathname}`;
    const ligacao = modoPremios
      ? ligacaoDoSorteioPremios(c.de, c.ate, c.x, sementesPremios, base)
      : ligacaoDoSorteio(c, base);
    try {
      await navigator.clipboard.writeText(ligacao);
      aviso(t("web_ligacao_copiada"), "aviso");
    } catch {
      aviso(ligacao, "aviso");
    }
  };

  // B11.8: ler o resultado em voz alta (Web Speech API, so no browser); sem suporte, o botao nem aparece
  const temVoz = typeof window !== "undefined" && "speechSynthesis" in window;
  const lerVoz = () => {
    if (!resultado) return;
    const falar = new SpeechSynthesisUtterance(`${t("web_sorteio_resultado")}: ${resultado.join(", ")}`);
    falar.lang = document.documentElement.lang;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(falar);
  };

  // B11.4: liga o sorteio (numero ja escolhido acima) ao PDF do cartao do vencedor, que o servidor desenha com `core.cartao_vencedor`
  const descarregarCartao = async () => {
    if (numeroEscolhido === null) return;
    setErroCartao("");
    try {
      const blob = await api.cartaoVencedorPdf({
        premio,
        numero: String(numeroEscolhido),
        desenho: desenhoCartao,
        evento,
      });
      guardarBlob(blob, "cartao-vencedor.pdf");
    } catch (x) {
      setErroCartao(textoDoErro(x, t));
    }
  };

  return (
    <div className="pagina">
      <section className="cartao sorteio">
        <h1>{t("web_sorteio")}</h1>
        <p className="texto-longo">{t("web_sorteio_intro")}</p>
        <div className="linha">
          <label>
            {t("de")}
            <input
              value={c.de}
              onChange={(e) => mudar("de", e.target.value)}
              inputMode="numeric"
              data-testid="sorteio-de"
            />
          </label>
          <label>
            {t("ate")}
            <input
              value={c.ate}
              onChange={(e) => mudar("ate", e.target.value)}
              inputMode="numeric"
              data-testid="sorteio-ate"
            />
          </label>
          {!modoPremios && (
            <label>
              {t("web_sorteio_quantos")}
              <input
                value={c.n}
                onChange={(e) => mudar("n", e.target.value)}
                inputMode="numeric"
                data-testid="sorteio-n"
              />
            </label>
          )}
        </div>
        <label>
          {t("web_saltar")}
          <input
            value={c.x}
            onChange={(e) => mudar("x", e.target.value)}
            placeholder="13, 100-110"
            data-testid="sorteio-x"
          />
        </label>
        <label className="opcao">
          <input
            type="checkbox"
            checked={modoPremios}
            onChange={(e) => setModoPremios(e.target.checked)}
            data-testid="sorteio-modo-premios"
          />
          {t("web_sorteio_premios")}
        </label>
        {modoPremios ? (
          <div className="premios-independentes">
            {sementesPremios.map((semente, i) => (
              // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
              <div className="linha" key={i}>
                <label>
                  {t("web_sorteio_premio_semente", { n: i + 1 })}
                  <input
                    value={semente}
                    onChange={(e) => mudarSementePremio(i, e.target.value)}
                    maxLength={MAX_SEMENTE}
                    autoComplete="off"
                    data-testid={`sorteio-premio-${i}-semente`}
                  />
                </label>
                {sementesPremios.length > 1 && (
                  <button
                    type="button"
                    className="secundario"
                    onClick={() => removerPremio(i)}
                    data-testid={`sorteio-premio-${i}-remover`}
                  >
                    {t("web_calendario_remover")}
                  </button>
                )}
              </div>
            ))}
            <div className="botoes">
              {sementesPremios.length < MAX_PREMIOS && (
                <button
                  type="button"
                  className="secundario"
                  onClick={acrescentarPremio}
                  data-testid="sorteio-premio-mais"
                >
                  {t("web_sorteio_premio_mais")}
                </button>
              )}
              <button
                type="button"
                onClick={() => executarPremios(c.de, c.ate, c.x, sementesPremios)}
                data-testid="sorteio-sortear"
              >
                {t("web_sorteio_sortear")}
              </button>
            </div>
          </div>
        ) : (
          <>
            <label>
              {t("web_sorteio_semente")}
              <input
                value={c.s}
                onChange={(e) => mudar("s", e.target.value)}
                maxLength={MAX_SEMENTE}
                autoComplete="off"
                aria-describedby="dica-semente"
                data-testid="sorteio-semente"
              />
            </label>
            <p className="suave dica" id="dica-semente">
              {t("web_sorteio_semente_dica")}
            </p>
            <div className="botoes">
              <button
                type="button"
                className="secundario"
                onClick={() => void usarDrand()}
                data-testid="sorteio-drand"
              >
                {t("web_sorteio_drand")}
              </button>
              <button type="button" onClick={() => executar(c)} data-testid="sorteio-sortear">
                {t("web_sorteio_sortear")}
              </button>
            </div>
          </>
        )}
        {erro && (
          <p role="alert" className="cor-aviso" data-testid="sorteio-erro">
            {erro}
          </p>
        )}
        {resultado && (
          <div className="sorteados" data-testid="sorteio-resultado">
            <h2>{t("web_sorteio_resultado")}</h2>
            <ol>
              {resultado.map((n, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
                <li key={i}>{n}</li>
              ))}
            </ol>
            <button
              type="button"
              className="texto"
              onClick={() => void copiar()}
              data-testid="sorteio-copiar"
            >
              {t("web_copiar_ligacao")}
            </button>
            {temVoz && (
              <button type="button" className="texto" onClick={lerVoz} data-testid="sorteio-ler-voz">
                {t("web_sorteio_ler_voz")}
              </button>
            )}
            <div className="cartao-vencedor" data-testid="sorteio-cartao">
              <h3>{t("web_cartao_titulo")}</h3>
              <label>
                {t("web_cartao_premio")}
                <input
                  value={premio}
                  onChange={(e) => setPremio(e.target.value)}
                  maxLength={60}
                  data-testid="cartao-premio"
                />
              </label>
              {resultado.length > 1 && (
                <label>
                  {t("web_cartao_numero_escolher")}
                  <select
                    value={numeroEscolhido ?? ""}
                    onChange={(e) => setNumeroEscolhido(Number(e.target.value))}
                    data-testid="cartao-numero"
                  >
                    {resultado.map((n, i) => (
                      // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
                      <option key={i} value={n}>
                        {n}
                      </option>
                    ))}
                  </select>
                </label>
              )}
              {qr && (
                <label>
                  {t("web_cartao_evento")}
                  <input
                    value={evento}
                    onChange={(e) => setEvento(e.target.value)}
                    maxLength={40}
                    data-testid="cartao-evento"
                  />
                </label>
              )}
              {qr && <p className="suave dica">{t("web_cartao_evento_dica")}</p>}
              <SeletorDesenho
                opcoes={DESENHOS}
                valor={desenhoCartao}
                aoEscolher={setDesenhoCartao}
                nomeDaLista={t("web_cartao_desenho")}
              />
              {erroCartao && (
                <p role="alert" className="cor-aviso" data-testid="sorteio-cartao-erro">
                  {erroCartao}
                </p>
              )}
              <button
                type="button"
                onClick={() => void descarregarCartao()}
                data-testid="sorteio-cartao-descarregar"
              >
                {t("web_cartao_descarregar")}
              </button>
            </div>
          </div>
        )}
        <p className="suave">{t("web_sorteio_como")}</p>
        <Back />
      </section>
    </div>
  );
}
