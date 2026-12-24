import { Component, type ReactNode, useCallback, useEffect, useState } from "react";
import { api, ErroRede } from "./api";
import { avisarErroDaPagina } from "./erroCliente";
import { useI18n } from "./i18n";

/** O que fica no lugar da página que falhou. Só recarrega depois de o servidor responder: sem rede o browser trocava o site pela página de erro dele. */
function Falha({ erro }: { erro: unknown }) {
  const { t } = useI18n();
  const [aTentar, setATentar] = useState(false);
  const deRede = erro instanceof ErroRede;
  const tentar = useCallback(async () => {
    setATentar(true);
    try {
      await api.saude();
      window.location.reload(); // o `React.lazy` guarda a falha: só uma página nova volta a pedir o ficheiro
    } catch {
      setATentar(false);
    }
  }, []);
  useEffect(() => {
    if (!deRede) return; // um erro do nosso código não se resolve por a rede voltar
    window.addEventListener("online", tentar);
    return () => window.removeEventListener("online", tentar);
  }, [deRede, tentar]);
  return (
    <div className="pagina pagina-falha">
      <section className="cartao texto-pagina" role="alert" data-testid="falha-da-pagina">
        <p>
          {deRede
            ? t("web_erro_rede")
            : t("erro_inesperado", { erro: erro instanceof Error ? erro.name : "?" })}
        </p>
        <button type="button" disabled={aTentar} onClick={() => void tentar()} data-testid="tentar-de-novo">
          {t("web_tentar_de_novo")}
        </button>
      </section>
    </div>
  );
}

interface Props {
  /** Mudar de página limpa a falha: o cabeçalho continua a servir para ir a outro sítio. */
  caminho: string;
  children: ReactNode;
}

/** Segura uma página que falhou (o ficheiro dela não chegou, ou rebentou ao desenhar) sem levar o resto do site atrás. */
export class LimiteDeErro extends Component<Props, { erro: unknown; falhou: boolean }> {
  state = { erro: null as unknown, falhou: false };
  static getDerivedStateFromError(erro: unknown) {
    return { erro, falhou: true };
  }
  componentDidCatch(erro: unknown) {
    avisarErroDaPagina(erro);
  }
  componentDidUpdate(antes: Props) {
    if (this.state.falhou && antes.caminho !== this.props.caminho)
      this.setState({ erro: null, falhou: false });
  }
  render() {
    return this.state.falhou ? <Falha erro={this.state.erro} /> : this.props.children;
  }
}
