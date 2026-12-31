import { useCallback, useEffect, useRef, useState } from "react";
import {
  CHAVE_QUADRO,
  deTexto,
  guardar,
  intervaloServe,
  lerGuardado,
  NOVO,
  paraTexto,
  type Quadro,
} from "./quadro";

const MAX_DESFAZER = 50;

export interface EstadoDoQuadro {
  q: Quadro;
  /** o que está guardado, tal e qual: serve para saber se outro separador o mudou */
  texto: string | null;
  /** o que está guardado não se consegue ler: não se toca nele sem a pessoa dizer */
  ilegivel: boolean;
  /** o browser não deixou guardar: o quadro vive só nesta página */
  porGuardar: boolean;
  anteriores: readonly Quadro[];
  /** a última mudança, para as letras de um nome se desfazerem de uma vez */
  ultima: string;
  /** muda quando o quadro passa a ser outro (outro separador, um ficheiro, «Apagar tudo») */
  vez: number;
}

function doTexto(texto: string | null | undefined, vez: number): EstadoDoQuadro {
  const base = { texto: texto ?? null, porGuardar: texto === undefined, anteriores: [], ultima: "", vez };
  try {
    return { ...base, q: texto ? deTexto(texto) : NOVO, ilegivel: false };
  } catch {
    return { ...base, q: NOVO, ilegivel: true };
  }
}

/** O quadro guardado neste browser: cada mudança parte do que lá está (outro separador pode tê-lo mudado) e grava-se logo. */
export function useQuadro() {
  const [estado, setEstado] = useState(() => doTexto(lerGuardado(), 0));
  const atual = useRef(estado);
  const passarA = useCallback((e: EstadoDoQuadro) => {
    atual.current = e;
    setEstado(e);
  }, []);

  /** O estado certo neste momento, com o que outro separador tenha gravado entretanto. */
  const reler = useCallback((): EstadoDoQuadro => {
    const a = atual.current;
    if (a.porGuardar) return a; // o que está nesta página é mais novo do que o guardado
    const texto = lerGuardado();
    return texto === undefined || texto === a.texto ? a : doTexto(texto, a.vez + 1);
  }, []);

  useEffect(() => {
    const aoMudar = (e: Event) => {
      if (e instanceof StorageEvent && e.key !== null && e.key !== CHAVE_QUADRO) return;
      const novo = reler();
      if (novo !== atual.current) passarA(novo);
    };
    window.addEventListener("storage", aoMudar);
    window.addEventListener("pageshow", aoMudar); // voltar atrás no telemóvel repõe a página como estava
    return () => {
      window.removeEventListener("storage", aoMudar);
      window.removeEventListener("pageshow", aoMudar);
    };
  }, [reler, passarA]);

  const gravar = useCallback(
    (e: EstadoDoQuadro, q: Quadro, mais: Partial<EstadoDoQuadro>) => {
      const texto = paraTexto(q);
      const guardou = guardar(texto);
      passarA({ ...e, q, texto: guardou ? texto : e.texto, porGuardar: !guardou, ...mais });
    },
    [passarA],
  );

  /** Aplica `fazer` ao quadro. Mudanças seguidas com a mesma `chave` contam como uma só para o «Desfazer». */
  const mudar = useCallback(
    (fazer: (q: Quadro) => Quadro, chave = "") => {
      const e = reler();
      const q = e.ilegivel ? e.q : fazer(e.q);
      if (q === e.q) return passarA(e);
      const junta = chave !== "" && chave === e.ultima;
      gravar(e, q, {
        anteriores: junta ? e.anteriores : [...e.anteriores, e.q].slice(-MAX_DESFAZER),
        ultima: chave,
      });
    },
    [reler, passarA, gravar],
  );

  const desfazer = useCallback(() => {
    const e = reler();
    const q = e.anteriores.at(-1);
    if (q) gravar(e, q, { anteriores: e.anteriores.slice(0, -1), ultima: "" });
    else passarA(e);
  }, [reler, gravar, passarA]);

  /** Troca o quadro todo pelo de um ficheiro; o que estava (se se lia) volta com «Desfazer». */
  const substituir = useCallback(
    (q: Quadro) => {
      const e = reler();
      const anteriores = e.ilegivel ? [] : [...e.anteriores, e.q].slice(-MAX_DESFAZER);
      gravar(e, q, { ilegivel: false, anteriores, ultima: "", vez: e.vez + 1 });
    },
    [reler, gravar],
  );

  /** Não fica nada: nem guardado, nem para desfazer. */
  const apagarTudo = useCallback(() => {
    const apagou = guardar(null);
    passarA({ ...doTexto(null, atual.current.vez + 1), porGuardar: !apagou });
  }, [passarA]);

  return { estado, mudar, desfazer, substituir, apagarTudo };
}

/** O número de um campo; vazio ou com outras coisas não serve. */
export function lerIntervaloEscrito(de: string, ate: string): [number, number] | null {
  if (![de, ate].every((v) => /^\s*\d{1,6}\s*$/.test(v))) return null;
  const par: [number, number] = [Number(de), Number(ate)];
  return intervaloServe(...par) ? par : null;
}
