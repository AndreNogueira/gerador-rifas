import {
  createContext,
  type ReactNode,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import { useI18n } from "./i18n";

export type TipoAviso = "aviso" | "erro";

interface Aberto {
  tipo: TipoAviso | "confirmar" | "perguntar";
  texto: string;
  rotulo?: string;
  valorInicial?: string;
  maxCaracteres?: number;
  resolverConfirmacao?: (confirmou: boolean) => void;
  resolverPergunta?: (resposta: string | null) => void;
}

interface Contexto {
  /** Mostra uma mensagem (como a caixa de aviso/erro da app Windows). */
  aviso: (texto: string, tipo?: TipoAviso) => void;
  /** Pede confirmação; devolve true se o utilizador confirmou. */
  confirmar: (texto: string, rotulo: string) => Promise<boolean>;
  /** Pede um texto (ex.: um nome); devolve `null` se cancelou, senão o texto (pode vir vazio). */
  perguntar: (
    texto: string,
    rotulo: string,
    valorInicial?: string,
    maxCaracteres?: number,
  ) => Promise<string | null>;
}

const Dialogos = createContext<Contexto | null>(null);

export function ProvedorDialogos({ children }: { children: ReactNode }) {
  const { t } = useI18n();
  const [aberto, setAberto] = useState<Aberto | null>(null);
  const [resposta, setResposta] = useState("");
  const el = useRef<HTMLDialogElement>(null);
  const entrada = useRef<HTMLInputElement>(null);

  const aviso = useCallback((texto: string, tipo: TipoAviso = "aviso") => setAberto({ tipo, texto }), []);
  const confirmar = useCallback(
    (texto: string, rotulo: string) =>
      new Promise<boolean>((resolverConfirmacao) =>
        setAberto({ tipo: "confirmar", texto, rotulo, resolverConfirmacao }),
      ),
    [],
  );
  const perguntar = useCallback(
    (texto: string, rotulo: string, valorInicial = "", maxCaracteres?: number) =>
      new Promise<string | null>((resolverPergunta) => {
        setResposta(valorInicial);
        setAberto({ tipo: "perguntar", texto, rotulo, valorInicial, maxCaracteres, resolverPergunta });
      }),
    [],
  );

  useEffect(() => {
    const d = el.current;
    if (!d) return;
    if (aberto && !d.open) {
      if (typeof d.showModal === "function") d.showModal();
      else d.setAttribute("open", "");
    }
    if (!aberto && d.open) d.close?.();
  }, [aberto]);

  useEffect(() => {
    if (aberto?.tipo === "perguntar") entrada.current?.focus();
  }, [aberto?.tipo]);

  function fecharConfirmacao(confirmou: boolean) {
    aberto?.resolverConfirmacao?.(confirmou);
    setAberto(null);
  }
  function fecharPergunta(valor: string | null) {
    aberto?.resolverPergunta?.(valor);
    setAberto(null);
  }

  const valor = useMemo(() => ({ aviso, confirmar, perguntar }), [aviso, confirmar, perguntar]);
  return (
    <Dialogos.Provider value={valor}>
      {children}
      <dialog
        ref={el}
        className={`dialogo ${aberto?.tipo ?? ""}`}
        data-testid="dialogo"
        aria-labelledby="dialogo-texto"
        onCancel={(e) => {
          e.preventDefault();
          if (aberto?.tipo === "perguntar") fecharPergunta(null);
          else fecharConfirmacao(false);
        }}
      >
        {aberto && (
          <form
            method="dialog"
            onSubmit={(e) => {
              e.preventDefault();
              if (aberto.tipo === "perguntar") fecharPergunta(resposta);
            }}
          >
            <p id="dialogo-texto" className="dialogo-texto" data-testid="dialogo-texto">
              {aberto.texto}
            </p>
            {aberto.tipo === "perguntar" && (
              <input
                ref={entrada}
                type="text"
                value={resposta}
                maxLength={aberto.maxCaracteres}
                onChange={(e) => setResposta(e.currentTarget.value)}
                data-testid="dialogo-entrada"
              />
            )}
            <div className="dialogo-botoes">
              {(aberto.tipo === "confirmar" || aberto.tipo === "perguntar") && (
                <button
                  type="button"
                  className="secundario"
                  onClick={() =>
                    aberto.tipo === "perguntar" ? fecharPergunta(null) : fecharConfirmacao(false)
                  }
                  data-testid="dialogo-cancelar"
                >
                  {t("cancelar")}
                </button>
              )}
              <button
                type="submit"
                onClick={(e) => {
                  if (aberto.tipo !== "perguntar") {
                    e.preventDefault();
                    fecharConfirmacao(true);
                  }
                }}
                data-testid="dialogo-ok"
              >
                {aberto.tipo === "confirmar" || aberto.tipo === "perguntar" ? aberto.rotulo : "OK"}
              </button>
            </div>
          </form>
        )}
      </dialog>
    </Dialogos.Provider>
  );
}

export function useDialogos(): Contexto {
  const c = useContext(Dialogos);
  if (!c) throw new Error("useDialogos fora do ProvedorDialogos");
  return c;
}
