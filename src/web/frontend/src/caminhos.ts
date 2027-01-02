/** Os artigos do blog (#198): o nome na API e o URL (o servidor tem a mesma tabela em `blog.ARTIGOS`). */
export const BLOG: Record<string, string> = {
  "/como-usar-o-gerador-de-rifas": "passos",
  "/desenhar-rifa-sem-programas": "editor",
  "/modelos-de-rifa-sem-canva": "galeria",
  "/numerar-milhares-de-rifas": "milhares",
  "/rifas-com-logotipo-e-cores": "marca",
  "/calcular-o-preco-da-rifa": "preco",
  "/rifas-com-codigo-qr": "qr",
  "/sorteio-de-rifa-sem-suspeitas": "sorteio",
  "/gerador-de-rifas-sem-conta": "semconta",
};

/** Os caminhos que têm página própria (fora dos guias, em `GUIAS`): o mesmo conjunto do `App.tsx`. Um caminho
 * fora daqui (e que não seja "/") é um 404 a sério, nunca o gerador silenciosamente. */
export const KNOWN_PATHS = [
  "/criar",
  "/tutorial",
  "/video",
  "/sobre",
  "/api-publica",
  "/sorteio",
  "/precario",
  "/editor",
  "/calculadora-de-rifa",
  "/calendario-de-atividades",
  "/cartaz",
  "/cartela-de-rifa",
  "/quadro-de-numeros",
  "/crachas-e-certificados",
  "/folhas-de-organizacao",
  "/cartoes-de-bingo",
  "/mapa-de-mesas",
  "/modelos-de-rifa",
  "/como-fazer",
  "/glossario-de-rifas",
  "/perguntas-frequentes",
  "/blog",
  "/como-usar-o-gerador-de-rifas",
  "/desenhar-rifa-sem-programas",
  "/modelos-de-rifa-sem-canva",
  "/numerar-milhares-de-rifas",
  "/rifas-com-logotipo-e-cores",
  "/calcular-o-preco-da-rifa",
  "/rifas-com-codigo-qr",
  "/sorteio-de-rifa-sem-suspeitas",
  "/gerador-de-rifas-sem-conta",
  "/comentarios",
  "/opiniao",
  "/reportar-problema",
  "/changelog",
  "/termos",
  "/privacidade",
  "/contacto",
  "/admin",
];

/**
 * O sorteio reduzido, para pôr noutros sites (#512). É o único endereço que o servidor deixa mostrar dentro de outro site (`app.py`), sempre escrito
 * assim: a língua vai em `?lingua=`, nunca num prefixo. Fora de `KNOWN_PATHS`: o resto do site nunca se desenha nele (`main.tsx`).
 */
export const INCORPORADO = "/sorteio-incorporado";
