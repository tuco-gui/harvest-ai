#!/usr/bin/env python3
"""Aplica exclusivamente sobre o checkout Deskcomm 1.126.0. Não executa deploy/migração."""
import argparse, pathlib, subprocess, sys
BASE = "41afb7bcc369bb62c1d0d19a6b1b77ab0e912314"
CHANGES = [
  [
    "lib/materiais/materiais.ts",
    "export type TipoDeMaterial = Extract<TipoDeMidiaComLegenda, 'document' | 'image'>;",
    "export type TipoDeMaterial = Extract<TipoDeMidiaComLegenda, 'document' | 'image' | 'video'>;"
  ],
  [
    "lib/materiais/materiais.ts",
    "  if (classificada.type !== 'document' && classificada.type !== 'image') {",
    "  if (classificada.type === 'video' && classificada.mime === 'video/mp4' && /\\.mp4$/i.test(caminho)) {\n    return { ok: true, type: 'video', mime: 'video/mp4' };\n  }\n  if (classificada.type !== 'document' && classificada.type !== 'image') {"
  ],
  [
    "lib/materiais/materiais.ts",
    "  if ((canal ?? '').toLowerCase() !== 'instagram') return true;",
    "  if (type === 'video') return (canal ?? 'whatsapp').toLowerCase() === 'whatsapp' && mime === 'video/mp4';\n  if ((canal ?? '').toLowerCase() !== 'instagram') return true;"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.ts",
    "    const nome = emLinha(m.nome, 80);",
    "    const tipo = m.type === 'video' ? 'VÍDEO MP4' : m.type === 'image' ? 'IMAGEM' : 'DOCUMENTO';\n    const nome = `${emLinha(m.nome, 80)} [${tipo}]`;"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.ts",
    "(use o id em `material_id`; o material vai como DOCUMENTO e o texto de `body` vira a legenda dele):",
    "(use o id em `material_id`; o material sai no formato listado: DOCUMENTO, IMAGEM ou VÍDEO MP4; o texto de `body` vira a legenda. Se o cliente pedir vídeo e houver vídeo pertinente, prefira o arquivo, não link):"
  ],
  [
    "lib/agent-engine/agent/inbound-turn.ts",
    "do id listado no fim desta descrição. O material vai junto como DOCUMENTO e o texto ",
    "do id listado no fim desta descrição. O material vai junto no formato listado (documento, imagem ou vídeo MP4) e o texto "
  ],
  [
    "lib/agent-engine/agent/inbound-turn.ts",
    "o material foi enviado como documento. Não o reenvie nesta conversa; ",
    "o material foi enviado no formato cadastrado. Não o reenvie nesta conversa; "
  ],
  [
    "lib/mcp/tools/messages.ts",
    "cadastrado, como documento no WhatsApp, com `body` de legenda.",
    "cadastrado, no formato permitido (documento, imagem ou vídeo MP4) no WhatsApp, com `body` de legenda."
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.test.ts",
    "it(\"vídeo e áudio declarados não são material de empresa\", () => {\n    expect(tipoDeMaterial(\"m.mp4\", \"video/mp4\")).toMatchObject({ ok: false });",
    "it(\"MP4 é aceito como vídeo; áudio e outros formatos de vídeo são recusados\", () => {\n    expect(tipoDeMaterial(\"m.mp4\", \"video/mp4\")).toEqual({ ok: true, type: \"video\", mime: \"video/mp4\" });\n    expect(tipoDeMaterial(\"m.mp4\", null)).toMatchObject({ ok: true, type: \"video\" });\n    expect(tipoDeMaterial(\"m.webm\", \"video/webm\")).toMatchObject({ ok: false });\n    expect(tipoDeMaterial(\"m.pdf\", \"video/mp4\")).toMatchObject({ ok: false });"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.test.ts",
    "    expect(materialCompativelComCanal(\"document\", \"application/vnd.ms-excel\", \"whatsapp\")).toBe(true);",
    "    expect(materialCompativelComCanal(\"document\", \"application/vnd.ms-excel\", \"whatsapp\")).toBe(true);\n    expect(materialCompativelComCanal(\"video\", \"video/mp4\", \"whatsapp\")).toBe(true);\n    expect(materialCompativelComCanal(\"video\", \"video/mp4\", \"instagram\")).toBe(false);"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.test.ts",
    "    expect(lista.map((m) => m.nome)).toEqual([\"Catálogo 2026\"]);\n    expect(lista[0]).toMatchObject({ quandoEnviar: \"quando pedirem o catálogo\", type: \"document\" });",
    "    expect(lista.map((m) => m.nome)).toEqual([\"Catálogo 2026\", \"Vídeo\"]);\n    expect(lista[0]).toMatchObject({ quandoEnviar: \"quando pedirem o catálogo\", type: \"document\" });\n    expect(lista[1]).toMatchObject({ type: \"video\", mime: \"video/mp4\" });\n    expect(descreverMateriais(lista)).toContain(\"VÍDEO MP4\");"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.test.ts",
    "  it(\"o nome do documento chega ao handler como `media_filename`\", () => {",
    "  it(\"MP4 chega ao handler como vídeo, sem rebaixar para documento\", () => {\n    const corpo = corpoDoEnvio({ ...base, body: \"Montagem\", media: { storagePath: \"m.mp4\", mime: \"video/mp4\", type: \"video\" }, materialId: MATERIAL }, \"k\");\n    expect(corpo).toMatchObject({ type: \"video\", media_storage_path: \"m.mp4\", media_mime: \"video/mp4\", metadata: { material_id: MATERIAL } });\n  });\n\n  it(\"o nome do documento chega ao handler como `media_filename`\", () => {"
  ],
  [
    "tests/invariants/crm-materiais-rls.test.ts",
    "    for (const imagem of [\"image/jpeg\", \"image/png\"]) expect(tipos.has(imagem)).toBe(true);",
    "    for (const imagem of [\"image/jpeg\", \"image/png\"]) expect(tipos.has(imagem)).toBe(true);\n    expect(tipos.has(\"video/mp4\")).toBe(true);"
  ]
]
MIGRATION = "-- Harvest: extensão opt-in do acervo nativo para MP4; preserva privacidade e demais MIME.\nupdate storage.buckets\nset allowed_mime_types = array_append(allowed_mime_types, 'video/mp4')\nwhere id = 'crm-materiais' and allowed_mime_types is not null\nand not ('video/mp4' = any(allowed_mime_types));\n"
MIGRATION_PATH = "supabase/migrations/20261129150000_9900_harvest_materiais_mp4.sql"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("checkout", type=pathlib.Path)
    ap.add_argument("--apply", action="store_true")
    args=ap.parse_args()
    root=args.checkout.resolve()
    head=subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()
    if head != BASE: sys.exit("Base divergente: "+head)
    if subprocess.check_output(["git","-C",str(root),"status","--porcelain"],text=True).strip(): sys.exit("Checkout não limpo")
    staged={}
    for path, before, after in CHANGES:
        p=root/path
        body=staged[p] if p in staged else p.read_text(encoding="utf-8")
        if body.count(before)!=1: sys.exit("Âncora divergente: "+path)
        staged[p]=body.replace(before,after,1)
    m=root/MIGRATION_PATH
    if m.exists(): sys.exit("Migração já existe")
    staged[m]=MIGRATION
    if args.apply:
        for p,body in staged.items(): p.write_text(body,encoding="utf-8")
    print(f"{len(CHANGES)} mudanças verificadas em {len(staged)} arquivos; "+("aplicadas" if args.apply else "simulação, nada gravado"))

if __name__ == "__main__": main()
