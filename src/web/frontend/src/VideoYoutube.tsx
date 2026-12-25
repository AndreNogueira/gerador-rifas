import { useState } from "react";
import { useI18n } from "./i18n";
import { Icone } from "./icones";

const YOUTUBE_CANAL = "https://www.youtube.com/@RaffleTicketMaker";

/**
 * Um vídeo do blog (B9): *facade* de clique-para-carregar, nunca um `<iframe>` automático (menos pedidos a terceiros
 * até a pessoa escolher ver o vídeo). Só depois do clique entra o `youtube-nocookie.com` (menos cookies do que
 * `youtube.com`). A `imagem` é servida por este site: antes do clique o browser não faz nenhum pedido ao YouTube. Sem `videoId`, mostra uma ligação ao canal verdadeiro — nunca
 * um vídeo inventado (CLAUDE.md §4: os URLs vêm do dono).
 */
export function VideoYoutube({
  videoId,
  titulo,
  imagem,
}: {
  videoId: string;
  titulo: string;
  imagem: string;
}) {
  const { t } = useI18n();
  const [carregado, setCarregado] = useState(false);
  if (!videoId) {
    return (
      <p className="video-youtube-canal">
        <a href={YOUTUBE_CANAL} target="_blank" rel="noopener noreferrer" data-testid="blog-video-canal">
          <Icone nome="externo" tamanho={16} />
          {t("web_blog_canal")}
        </a>
      </p>
    );
  }
  if (carregado) {
    return (
      <div className="video-youtube" data-testid="blog-video-embutido">
        <iframe
          src={`https://www.youtube-nocookie.com/embed/${encodeURIComponent(videoId)}?autoplay=1`}
          title={titulo}
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
          allowFullScreen
        />
      </div>
    );
  }
  return (
    <button
      type="button"
      className="video-youtube-facade"
      onClick={() => setCarregado(true)}
      aria-label={t("web_blog_video_abrir", { titulo })}
      data-testid="blog-video-facade"
      style={{ backgroundImage: `url(${imagem})` }}
    >
      <span className="video-youtube-play" aria-hidden="true">
        <Icone nome="video" tamanho={48} />
      </span>
    </button>
  );
}
