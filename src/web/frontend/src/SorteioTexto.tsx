import { useI18n } from "./i18n";
import { Ligacao } from "./rota";

/** O texto por baixo da ferramenta de `/sorteio`: para que serve, como se faz e como se confere (o mesmo que `seo._body_draw`). */
export function SorteioTexto() {
  const { t } = useI18n();
  const nomes = { sortear: t("web_sorteio_sortear"), saltar: t("web_saltar") };
  const seccao = (nome: string) => (
    <>
      <h2>{t(`web_sorteio_${nome}_t`)}</h2>
      <p className="texto-longo">{t(`web_sorteio_${nome}`, nomes)}</p>
    </>
  );
  return (
    <section className="cartao sobre" data-testid="sorteio-texto">
      {seccao("para")}
      <h2>{t("web_sorteio_passos_t")}</h2>
      <ol>
        {[1, 2, 3].map((i) => (
          <li key={i}>{t(`web_sorteio_passo${i}`, nomes)}</li>
        ))}
      </ol>
      {seccao("codigo")}
      {seccao("vendidos")}
      {seccao("legal")}
      <p>
        <Ligacao para="/perguntas-frequentes#autorizacao">{t("web_faq")}</Ligacao>
      </p>
      {seccao("conferir")}
      <p>
        <Ligacao para="/sorteio-de-rifa-verificavel">{t("web_lp_ver_guia")}</Ligacao>
      </p>
      <p>
        <Ligacao para="/criar">{t("web_lp_cta")}</Ligacao>
      </p>
    </section>
  );
}
