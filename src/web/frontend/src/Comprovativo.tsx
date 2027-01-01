import { useEffect, useState } from "react";
import { fazerComprovativo } from "./comprovativoImagem";
import { useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { descarregar, partilhar, partilhavel } from "./imagemCanvas";

/**
 * O comprovativo do bilhete em imagem (#508), junto da mensagem para o comprador. Primeiro faz-se e vê-se, depois partilha-se (a partilha do
 * browser exige um toque próprio). Só recebe o número e o «quando»: o nome do comprador nem chega aqui.
 */
export function Comprovativo({
  numero,
  quando,
  nomeInicial,
}: {
  numero: string;
  quando: string;
  nomeInicial: string;
}) {
  const { t } = useI18n();
  const { aviso } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  // enquanto não se mexer, segue o nome escrito no gerador
  const [escrito, setEscrito] = useState<string | null>(null);
  const rifa = escrito ?? nomeInicial;
  const [feita, setFeita] = useState<{ chave: string; ficheiro: File; url: string } | null>(null);
  useEffect(() => () => URL.revokeObjectURL(feita?.url ?? ""), [feita]);
  const textos = {
    cabecalho: t("web_comprovativo_titulo"),
    rifa: rifa.trim(),
    rotuloNumero: t("web_msg_comprador_numero"),
    sorteio: t("web_sorteio"),
    quando,
    aviso: t("web_comprovativo_aviso"),
  };
  const chave = JSON.stringify([numero, textos]);
  const pronta = feita?.chave === chave ? feita : null; // mudou alguma coisa do que lá está escrito: já não serve

  const fazer = () =>
    correr("imagem", async () => {
      try {
        const ficheiro = await fazerComprovativo(numero, textos);
        setFeita({ chave, ficheiro, url: URL.createObjectURL(ficheiro) });
      } catch {
        aviso(t("web_quadro_imagem_erro"), "erro");
      }
    });

  const podePartilhar = !!pronta && partilhavel([pronta.ficheiro]);
  return (
    <div className="comprovativo" data-testid="comprovativo">
      <label>
        {t("web_comprovativo_rifa")}
        <input
          value={rifa}
          onChange={(e) => setEscrito(e.target.value)}
          maxLength={80}
          data-testid="comprovativo-rifa"
        />
      </label>
      <p>{t("web_comprovativo_privado")}</p>
      {!pronta && (
        <button
          type="button"
          className="secundario"
          disabled={numero === ""}
          {...estado("imagem")}
          onClick={() => void fazer()}
          data-testid="comprovativo-fazer"
        >
          {t("web_comprovativo_botao")}
        </button>
      )}
      {pronta && (
        <>
          <img
            src={pronta.url}
            // o que está escrito na imagem, para quem usa leitor de ecrã
            alt={[
              textos.cabecalho,
              textos.rifa,
              `${textos.rotuloNumero}: ${numero}`,
              `${textos.sorteio}: ${quando}`,
              textos.aviso,
            ]
              .filter(Boolean)
              .join(". ")}
            data-testid="comprovativo-previa"
          />
          <div className="botoes">
            {podePartilhar && (
              <button
                type="button"
                onClick={() => void partilhar([pronta.ficheiro])}
                data-testid="comprovativo-partilhar"
              >
                <Icone nome="partilhar" />
                {t("web_partilhar")}
              </button>
            )}
            <button
              type="button"
              className={podePartilhar ? "secundario" : undefined}
              onClick={() => void descarregar([pronta.ficheiro])}
              data-testid="comprovativo-descarregar"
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
