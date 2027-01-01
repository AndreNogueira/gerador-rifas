import { useState } from "react";
import { Comprovativo } from "./Comprovativo";
import { useI18n } from "./i18n";
import { Icone } from "./icones";

/**
 * B11.7: a mensagem pronta para o WhatsApp a um comprador, escrita a partir do que já está na folha de controlo em
 * papel (número do bilhete, nome, contacto) — só no browser, nada se envia nem se guarda. O botão abre o WhatsApp
 * (`wa.me`) já com o texto escrito, para quem vende escolher o contacto a quem enviar.
 */
export function MensagemComprador({ nomeDaRifa = "" }: { nomeDaRifa?: string }) {
  const { t } = useI18n();
  const [numero, setNumero] = useState("");
  const [nome, setNome] = useState("");
  const [quando, setQuando] = useState("");
  const pronto = numero.trim() !== "";
  const texto = nome.trim()
    ? t("web_msg_comprador_com_nome", {
        nome: nome.trim(),
        numero: numero.trim(),
        quando: quando.trim() || t("web_msg_comprador_combinar"),
      })
    : t("web_msg_comprador_sem_nome", {
        numero: numero.trim(),
        quando: quando.trim() || t("web_msg_comprador_combinar"),
      });

  return (
    <div className="mensagem-comprador" data-testid="mensagem-comprador">
      <label>
        {t("web_msg_comprador_numero")}
        <input
          value={numero}
          onChange={(e) => setNumero(e.target.value)}
          maxLength={20}
          data-testid="msg-comprador-numero"
        />
      </label>
      <label>
        {t("web_msg_comprador_nome")}
        <input
          value={nome}
          onChange={(e) => setNome(e.target.value)}
          maxLength={100}
          data-testid="msg-comprador-nome"
        />
      </label>
      <label>
        {t("web_msg_comprador_quando")}
        <input
          value={quando}
          onChange={(e) => setQuando(e.target.value)}
          placeholder={t("web_msg_comprador_quando_exemplo")}
          maxLength={100}
          data-testid="msg-comprador-quando"
        />
      </label>
      <textarea
        readOnly
        value={texto}
        rows={3}
        aria-label={t("web_msg_comprador_texto_aria")}
        data-testid="msg-comprador-texto"
      />
      <button
        type="button"
        disabled={!pronto}
        onClick={() => window.open(`https://wa.me/?text=${encodeURIComponent(texto)}`, "_blank", "noopener")}
        data-testid="msg-comprador-whatsapp"
      >
        <Icone nome="whatsapp" />
        {t("web_msg_comprador_whatsapp")}
      </button>
      <Comprovativo
        numero={numero.trim()}
        quando={quando.trim() || t("web_msg_comprador_combinar")}
        nomeInicial={nomeDaRifa}
      />
    </div>
  );
}
