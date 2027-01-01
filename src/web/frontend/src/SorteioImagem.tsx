import { useEffect, useState } from "react";
import { useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { localeDe, useI18n } from "./i18n";
import { Icone } from "./icones";
import { descarregar, partilhar, partilhavel } from "./imagemCanvas";
import { legivel, type ProvaDaLista } from "./listaSorteio";
import { FORMATOS, type Formato, fazerImagem } from "./sorteioImagem";
import { dataDeFeito } from "./sorteiosFeitos";

/**
 * A imagem do resultado, para as redes sociais (#511). Só se desenha com o resultado à vista. Primeiro faz-se e vê-se, depois partilha-se.
 * O prémio entra só com a caixa marcada, que abre sempre desligada.
 */
export function SorteioImagem({
  numeros,
  titulo,
  premio,
  numeroPremiado,
  lista,
  ligacao,
  relativa,
}: {
  numeros: readonly number[];
  titulo: string;
  premio: string;
  numeroPremiado: number | null;
  lista: ProvaDaLista | null;
  /** a ligação completa, que vai no texto da partilha */
  ligacao: string;
  /** a pesquisa e o fragmento, como na lista dos sorteios feitos */
  relativa: string;
}) {
  const { t, lingua } = useI18n();
  const { aviso } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const [formato, setFormato] = useState<Formato>("quadrado");
  const [comPremio, setComPremio] = useState(false);
  const [feita, setFeita] = useState<{ chave: string; ficheiro: File; url: string } | null>(null);
  useEffect(() => () => URL.revokeObjectURL(feita?.url ?? ""), [feita]);

  const linhaDoPremio =
    comPremio && premio.trim()
      ? t("web_sorteio_img_premio_linha", {
          premio:
            numeros.length > 1 && numeroPremiado !== null
              ? `${premio.trim()} → ${numeroPremiado}`
              : premio.trim(),
        })
      : "";
  // mudou alguma coisa do que lá está escrito: a imagem já não serve
  const chave = JSON.stringify([relativa, titulo, linhaDoPremio, formato, lingua]);
  const pronta = feita?.chave === chave ? feita : null;

  const fazer = () =>
    correr("fazer", async () => {
      try {
        const data = new Date(dataDeFeito(relativa) ?? Date.now()).toLocaleString(localeDe(lingua), {
          dateStyle: "long",
          timeStyle: "short",
        });
        const { host, pathname } = window.location;
        const ficheiro = await fazerImagem(numeros, formato, {
          titulo: titulo || t("web_sorteio"),
          premio: linhaDoPremio,
          resultado: t("web_sorteio_resultado"),
          lista: lista
            ? [
                t("web_sorteio_lista_entram", { n: lista.quantos.toLocaleString(localeDe(lingua)) }),
                `${t("web_sorteio_lista_impressao")} ${legivel(lista.impressao.slice(0, 16))}…`,
              ]
            : [],
          data,
          verificar: t("web_sorteio_img_verificar", { endereco: host + pathname.replace(/\/$/, "") }),
        });
        setFeita({ chave, ficheiro, url: URL.createObjectURL(ficheiro) });
      } catch {
        aviso(t("web_sorteio_img_erro"), "erro");
      }
    });

  const podePartilhar = !!pronta && partilhavel([pronta.ficheiro]);
  return (
    <div className="imagem-sorteio" data-testid="sorteio-imagem">
      <h3>{t("web_sorteio_img")}</h3>
      <fieldset>
        <legend>{t("web_sorteio_img_formato")}</legend>
        {(Object.keys(FORMATOS) as Formato[]).map((f) => (
          <label className="opcao" key={f}>
            <input
              type="radio"
              name="formato-imagem"
              checked={formato === f}
              onChange={() => setFormato(f)}
              data-testid={`sorteio-imagem-${f}`}
            />
            {t(`web_sorteio_img_${f}`)}
          </label>
        ))}
      </fieldset>
      {premio.trim() && (
        <label className="opcao">
          <input
            type="checkbox"
            checked={comPremio}
            onChange={(e) => setComPremio(e.target.checked)}
            data-testid="sorteio-imagem-premio"
          />
          {t("web_sorteio_img_premio")}
        </label>
      )}
      {!pronta && (
        <div className="botoes">
          <button
            type="button"
            className="secundario"
            {...estado("fazer")}
            onClick={() => void fazer()}
            data-testid="sorteio-imagem-fazer"
          >
            {t("web_sorteio_img_fazer")}
          </button>
        </div>
      )}
      {pronta && (
        <>
          <img
            src={pronta.url}
            alt={t("web_sorteio_img_alt", { numeros: numeros.join(", ") })}
            data-testid="sorteio-imagem-previa"
          />
          <div className="botoes">
            {podePartilhar && (
              <button
                type="button"
                onClick={() =>
                  void partilhar(
                    [pronta.ficheiro],
                    `${t("web_sorteio_partilhar_texto", { numeros: numeros.join(", ") })} ${ligacao}`,
                  )
                }
                data-testid="sorteio-imagem-partilhar"
              >
                <Icone nome="partilhar" />
                {t("web_partilhar")}
              </button>
            )}
            <button
              type="button"
              className={podePartilhar ? "secundario" : undefined}
              onClick={() => void descarregar([pronta.ficheiro])}
              data-testid="sorteio-imagem-descarregar"
            >
              <Icone nome="descarregar" />
              {t("web_descarregar")}
            </button>
          </div>
        </>
      )}
    </div>
  );
}
