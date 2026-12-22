import "fake-indexeddb/auto";
import { beforeEach, describe, expect, it } from "vitest";
import * as guardados from "./guardados";

const opcoes: guardados.OpcoesGuardado = {
  nome_saida: "rifa-natal",
  inicio: "1",
  fim: "500",
  digitos: "4",
  modo: "varios",
  por_ficheiro: "300",
  papel: "A4",
  margem: "5",
  prefixos: "",
  saltar: "",
  cor_serie: "",
  cor_numeros: "",
};

async function limparTudo() {
  for (const g of await guardados.listar()) await guardados.apagar(g.nome);
}

beforeEach(async () => {
  await limparTudo();
});

describe("os meus guardados", () => {
  it("guarda, lista e obtém de volta (sem ficheiros)", async () => {
    expect(await guardados.listar()).toEqual([]);
    expect(await guardados.guardar("Rifa de Natal", opcoes, null, null)).toBe("ok");
    const lista = await guardados.listar();
    expect(lista).toHaveLength(1);
    expect(lista[0]?.nome).toBe("Rifa de Natal");

    const g = await guardados.obter("Rifa de Natal");
    expect(g?.opcoes).toEqual(opcoes);
    expect(g?.template).toBeNull();
    expect(g?.algarismos).toBeNull();
  });

  it("guarda com os ficheiros e devolve-os iguais", async () => {
    const template = new File([new Uint8Array([1, 2, 3])], "modelo.pdf", { type: "application/pdf" });
    const algarismos = new File([new Uint8Array([9, 9])], "digitos.png", { type: "image/png" });
    await guardados.guardar("Rifa da escola", opcoes, template, algarismos);
    const g = await guardados.obter("Rifa da escola");
    if (!g?.template) throw new Error("esperava um template guardado");
    expect(g.template.name).toBe("modelo.pdf");
    const dados = await g.template.arrayBuffer();
    expect(Array.from(new Uint8Array(dados))).toEqual([1, 2, 3]);
    expect(g.algarismos?.name).toBe("digitos.png");
  });

  it("substitui pelo nome, mantendo só um", async () => {
    await guardados.guardar("A", opcoes, null, null);
    await guardados.guardar("A", { ...opcoes, fim: "999" }, null, null);
    const lista = await guardados.listar();
    expect(lista).toHaveLength(1);
    expect((await guardados.obter("A"))?.opcoes.fim).toBe("999");
  });

  it("nome vazio ou só espaços é inválido", async () => {
    expect(await guardados.guardar("", opcoes, null, null)).toBe("nome_invalido");
    expect(await guardados.guardar("   ", opcoes, null, null)).toBe("nome_invalido");
    expect(await guardados.listar()).toEqual([]);
  });

  it(`nome até ${guardados.MAX_NOME} carateres é válido, mais que isso é inválido`, async () => {
    expect(await guardados.guardar("x".repeat(guardados.MAX_NOME), opcoes, null, null)).toBe("ok");
    expect(await guardados.guardar("x".repeat(guardados.MAX_NOME + 1), opcoes, null, null)).toBe(
      "nome_invalido",
    );
  });

  it(`recusa o guardado número ${guardados.MAX_GUARDADOS + 1}, mas substituir um existente continua a funcionar`, async () => {
    for (let i = 0; i < guardados.MAX_GUARDADOS; i++) await guardados.guardar(`R${i}`, opcoes, null, null);
    expect(await guardados.guardar("Novo", opcoes, null, null)).toBe("limite");
    expect(await guardados.guardar("R0", { ...opcoes, fim: "2" }, null, null)).toBe("ok");
    expect(await guardados.listar()).toHaveLength(guardados.MAX_GUARDADOS);
  });

  it("apagar remove-o, e apagar o que não existe não falha", async () => {
    await guardados.guardar("A", opcoes, null, null);
    await guardados.apagar("A");
    expect(await guardados.listar()).toEqual([]);
    await expect(guardados.apagar("não existe")).resolves.toBeUndefined();
  });

  it("obter um nome que não existe devolve null", async () => {
    expect(await guardados.obter("não existe")).toBeNull();
  });
});
