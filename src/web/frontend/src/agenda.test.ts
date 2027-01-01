import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { desvios } from "./agenda";

describe("o desvio do fuso para o ficheiro da agenda", () => {
  const antes = process.env.TZ;
  beforeAll(() => {
    process.env.TZ = "Europe/Lisbon";
  });
  afterAll(() => {
    process.env.TZ = antes;
  });

  it("segue a hora de verão do próprio dia", () => {
    expect(desvios("2027-07-10", "19:00", "23:00")).toEqual({ desvio_inicio: 60, desvio_fim: 60 });
    expect(desvios("2027-12-10", "19:00", "")).toEqual({ desvio_inicio: 0, desvio_fim: 0 });
  });

  it("um fim depois da meia-noite é no dia seguinte, já depois da mudança da hora", () => {
    expect(desvios("2027-10-30", "23:00", "03:00")).toEqual({ desvio_inicio: 60, desvio_fim: 0 });
  });

  it("sem dia ou sem hora não há fusos", () => {
    expect(desvios("2027-07-10", "", "")).toEqual({ desvio_inicio: 0, desvio_fim: 0 });
    expect(desvios("", "19:00", "")).toEqual({ desvio_inicio: 0, desvio_fim: 0 });
  });
});
