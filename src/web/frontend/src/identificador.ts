// O identificador de cada rifa que vai no código do QR (espelha core/qr.py): 8 caracteres ao acaso, sem 0, 1, 8 nem 9.
// O servidor não o guarda: fica no formulário, nos guardados e na ligação partilhada, para se poder reimprimir a mesma rifa.
const LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";

/** Um identificador novo, como se mostra: «K7QM-2XWP». */
export function novoIdentificador(): string {
  const id = Array.from(crypto.getRandomValues(new Uint8Array(8)), (b) => LETRAS[b % 32]).join("");
  return `${id.slice(0, 4)}-${id.slice(4)}`;
}

/** O servidor aceita minúsculas, espaços e hífenes. */
export const identificadorValido = (v: string): boolean => /^[A-Z2-7]{8}$/i.test(v.replace(/[\s-]/g, ""));
