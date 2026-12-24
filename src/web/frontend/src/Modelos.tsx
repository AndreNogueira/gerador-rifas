import { DESENHOS } from "./Galeria";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { Ligacao } from "./rota";

// Os grupos por ocasião (os mesmos de `seo._TEMPLATE_GROUPS`); o último leva todos os outros desenhos.
const GRUPOS: [string, string[]][] = [
  ["web_modelos_natal", ["natal", "inverno", "magusto", "vindima"]],
  ["web_modelos_verao", ["santos", "arraial", "quermesse", "praia", "festival"]],
  ["web_modelos_escola", ["escola", "bombeiros", "futebol"]],
];
const AGRUPADOS = GRUPOS.flatMap(([, ids]) => ids);
const TODOS: [string, string[]][] = [
  ...GRUPOS,
  ["web_modelos_outras", DESENHOS.map((d) => d.id as string).filter((id) => !AGRUPADOS.includes(id))],
];
const nomeDe = (id: string) => DESENHOS.find((d) => d.id === id)?.nome ?? id;

/** `/modelos-de-rifa` (#313): os desenhos da galeria; carregar num abre o gerador com ele já escolhido (`/criar?galeria=<id>`). */
export function Modelos() {
  const { t, lingua } = useI18n();
  return (
    <div className="pagina">
      <article className="cartao texto-pagina modelos">
        <h1>{t("web_modelos_t")}</h1>
        <p className="texto-longo">{t("web_modelos_intro")}</p>
        <p className="guia-ligacoes">
          <Ligacao para="/criar" className="botao">
            {t("web_lp_cta")}
          </Ligacao>
        </p>
        {TODOS.map(([chave, ids]) => (
          <section key={chave}>
            <h2>{t(chave)}</h2>
            <ul className="lista-modelos">
              {ids.map((id) => (
                <li key={id}>
                  <Ligacao para={`/criar?galeria=${id}`}>
                    <img
                      src={`/galeria/${id}-${lingua}.webp`}
                      alt={t("web_modelos_alt", { nome: nomeDe(id) })}
                      width={288}
                      height={83}
                      loading="lazy"
                      decoding="async"
                    />
                  </Ligacao>
                </li>
              ))}
            </ul>
          </section>
        ))}
        <h2>{t("web_modelos_folha_t")}</h2>
        <p className="texto-longo">{t("web_modelos_folha")}</p>
        <h2>{t("web_sorteio_passos_t")}</h2>
        <ol>
          {[1, 2, 3].map((i) => (
            <li key={i}>{t(`web_modelos_passo${i}`)}</li>
          ))}
        </ol>
        <h2>{t("web_faq")}</h2>
        {["canva", "logo", "papel"].map((n) => (
          <section key={n}>
            <h3>{t(`web_modelos_${n}`)}</h3>
            <p>{t(`web_modelos_${n}_r`)}</p>
          </section>
        ))}
        <p className="guia-ligacoes">
          <Ligacao para="/como-numerar-bilhetes-de-rifa" className="botao secundario">
            {t("web_lp_ver_guia")}
          </Ligacao>
          <Ligacao para="/tutorial" className="botao secundario">
            {t("tut_titulo")}
          </Ligacao>
        </p>
        <Back />
      </article>
    </div>
  );
}
