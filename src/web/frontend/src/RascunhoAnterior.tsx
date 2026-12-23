import { useCallback, useEffect, useState } from "react";
import { useI18n } from "./i18n";

interface Copia<T> {
  /** O rascunho que a pessoa tinha quando abriu uma ligação partilhada; `null` se não tinha nada seu. */
  meu: T | null;
  /** O que veio da última ligação: enquanto o rascunho for igual a isto, não é trabalho da pessoa. */
  aberto: string;
}

function ler<T>(chave: string): Copia<T> {
  try {
    const c = JSON.parse(localStorage.getItem(chave) ?? "null") as Partial<Copia<T>> | null;
    if (c && typeof c === "object")
      return { meu: c.meu ?? null, aberto: typeof c.aberto === "string" ? c.aberto : "" };
  } catch {
    /* sem armazenamento ou cópia estragada */
  }
  return { meu: null, aberto: "" };
}

/**
 * Abrir uma ligação partilhada substitui o rascunho da página: aqui guarda-se uma cópia (só uma, só neste browser) do que a pessoa tinha, para
 * poder voltar. Chamar depois do efeito que grava o rascunho: assim, com imagens grandes, o antigo já saiu quando a cópia se grava.
 */
export function useRascunhoAnterior<T>(chaveDoRascunho: string) {
  const chave = `${chaveDoRascunho}.anterior`;
  const [copia, setCopia] = useState<Copia<T>>(() => ler<T>(chave));

  useEffect(() => {
    try {
      if (copia.meu || copia.aberto) localStorage.setItem(chave, JSON.stringify(copia));
      else localStorage.removeItem(chave);
    } catch {
      /* sem armazenamento (ou sem espaço): a cópia só dura esta visita */
    }
  }, [chave, copia]);

  /** Vai abrir-se `aberto`. `atual` é o rascunho se tem trabalho (`null` se não); o que só veio de outra ligação não substitui a cópia. */
  const guardar = useCallback(
    (atual: T | null, assinaturaAtual: string, aberto: string) =>
      setCopia((c) => ({ meu: atual && assinaturaAtual !== c.aberto ? atual : c.meu, aberto })),
    [],
  );
  const largar = useCallback(() => setCopia((c) => ({ ...c, meu: null })), []);
  return { meu: copia.meu, aberto: copia.aberto, guardar, largar };
}

/** O aviso (não bloqueia nada) de que o rascunho da pessoa ficou guardado, com as duas saídas. */
export function AvisoRascunhoAnterior({ aoVoltar, aoFicar }: { aoVoltar: () => void; aoFicar: () => void }) {
  const { t } = useI18n();
  return (
    <div className="cartao texto-pagina rascunho-anterior" role="status" data-testid="rascunho-anterior">
      <p>{t("web_partilha_guardado")}</p>
      <div className="linha">
        <button type="button" onClick={aoVoltar} data-testid="rascunho-voltar">
          {t("web_partilha_voltar")}
        </button>
        <button type="button" className="secundario" onClick={aoFicar} data-testid="rascunho-ficar">
          {t("web_partilha_ficar")}
        </button>
      </div>
    </div>
  );
}
