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
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.ts",
    "import type { CopiarMaterial } from '@/lib/materiais/copiar-no-storage';",
    "import type { CopiarMaterial } from '@/lib/materiais/copiar-no-storage';\nimport { MAX_VIDEO_MATERIAL_BYTES } from '@/lib/materiais/video-mp4';"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.ts",
    "  if (tamanho > TAMANHO_MAXIMO_DO_MATERIAL) {",
    "  const limite = tipo.type === 'video' ? MAX_VIDEO_MATERIAL_BYTES : TAMANHO_MAXIMO_DO_MATERIAL;\n  if (tamanho > limite) {"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.ts",
    "acima do limite de ` +\n        `${tamanhoLegivel(TAMANHO_MAXIMO_DO_MATERIAL)}",
    "acima do limite de ` +\n        `${tamanhoLegivel(limite)}"
  ],
  [
    "lib/agent-engine/agent/materiais-da-empresa.test.ts",
    "  it(\"arquivo acima do teto de mídia → recusa\", async () => {",
    "  it(\"prepara MP4 vinculado à organização e mantém type video\", async () => {\n    const { resultado, copiar } = preparar({ ...MATERIAL_PRONTO, storage_path: `${ORG}/99999999-2222-4333-8444-555555555555.mp4`, mime: \"video/mp4\" });\n    expect(await resultado).toMatchObject({ ok: true, anexo: { type: \"video\", mime: \"video/mp4\" } });\n    expect(copiar).toHaveBeenCalledTimes(1);\n  });\n\n  it(\"recusa vídeo acima de 16 MiB antes de copiar\", async () => {\n    const { resultado, copiar } = preparar({ ...MATERIAL_PRONTO, storage_path: `${ORG}/99999999-2222-4333-8444-555555555555.mp4`, mime: \"video/mp4\", tamanho: 16 * 1024 * 1024 + 1 });\n    expect(await resultado).toMatchObject({ ok: false, code: \"material_grande_demais\" });\n    expect(copiar).not.toHaveBeenCalled();\n  });\n\n  it(\"arquivo acima do teto de mídia → recusa\", async () => {"
  ]
]
MIGRATION = "-- Harvest: extensão opt-in do acervo nativo para MP4; preserva privacidade e demais MIME.\nupdate storage.buckets\nset allowed_mime_types = array_append(allowed_mime_types, 'video/mp4')\nwhere id = 'crm-materiais' and allowed_mime_types is not null\nand not ('video/mp4' = any(allowed_mime_types));\n"
MIGRATION_PATH = "supabase/migrations/20261129150000_9900_harvest_materiais_mp4.sql"

NEW_FILES = {
  "lib/materiais/video-mp4.ts": "/** MP4 only: opt-in, safe format for the native WhatsApp material library. */\nexport const MAX_VIDEO_MATERIAL_BYTES = 16 * 1024 * 1024;\nconst ACCEPTED_BRANDS = new Set([\"isom\", \"iso2\", \"iso4\", \"iso5\", \"iso6\", \"mp41\", \"mp42\", \"avc1\", \"M4V \"]);\n\n/** Check the container structure. The upload route also verifies a real video stream with ffprobe. */\nexport function validarVideoMp4(bytes: Uint8Array, filename: string, mime: string): boolean {\n  if (bytes.byteLength < 32 || bytes.byteLength > MAX_VIDEO_MATERIAL_BYTES) return false;\n  if (!/\\.mp4$/i.test(filename) || mime.split(\";\")[0]!.trim().toLowerCase() !== \"video/mp4\") return false;\n  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);\n  const ascii = (start: number) => String.fromCharCode(...bytes.subarray(start, start + 4));\n  const ftypSize = view.getUint32(0);\n  if (ascii(4) !== \"ftyp\" || ftypSize < 16 || ftypSize > bytes.length || ftypSize > 4096 || ftypSize % 4 !== 0) return false;\n  let brandOk = ACCEPTED_BRANDS.has(ascii(8));\n  for (let i = 16; i + 4 <= ftypSize && !brandOk; i += 4) brandOk = ACCEPTED_BRANDS.has(ascii(i));\n  if (!brandOk) return false;\n  let offset = ftypSize;\n  let hasMoov = false;\n  let hasMdat = false;\n  // Reject truncated files and malformed extended lengths before inspecting the stream.\n  for (let count = 0; offset < bytes.length && count < 1024; count++) {\n    if (offset + 8 > bytes.length) return false;\n    const type = ascii(offset + 4);\n    let size = view.getUint32(offset);\n    let header = 8;\n    if (size === 1) {\n      if (offset + 16 > bytes.length) return false;\n      const wide = view.getBigUint64(offset + 8);\n      if (wide > BigInt(bytes.length - offset)) return false;\n      size = Number(wide);\n      header = 16;\n    } else if (size === 0) size = bytes.length - offset;\n    if (size < header || size > bytes.length - offset) return false;\n    if (type === \"moov\" && size > header) hasMoov = true;\n    if (type === \"mdat\" && size > header) hasMdat = true;\n    offset += size;\n  }\n  return offset === bytes.length && hasMoov && hasMdat;\n}\n",
  "lib/materiais/video-mp4.test.ts": "import { describe, expect, it } from \"vitest\";\nimport { MAX_VIDEO_MATERIAL_BYTES, validarVideoMp4 } from \"./video-mp4\";\nconst header = [0,0,0,20,102,116,121,112,105,115,111,109,0,0,0,0,109,112,52,50];\nconst mp4 = () => Uint8Array.from([...header,0,0,0,9,109,111,111,118,1,0,0,0,9,109,100,97,116,1]);\ndescribe(\"MP4 material container structure\", () => {\n  it(\"accepts structurally complete container with required boxes\", () => expect(validarVideoMp4(mp4(), \"montagem.mp4\", \"video/mp4\")).toBe(true));\n  it(\"rejects mislabeled files\", () => {\n    expect(validarVideoMp4(mp4(), \"montagem.pdf\", \"video/mp4\")).toBe(false);\n    expect(validarVideoMp4(mp4(), \"montagem.mp4\", \"application/pdf\")).toBe(false);\n    expect(validarVideoMp4(new Uint8Array(32), \"falso.mp4\", \"video/mp4\")).toBe(false);\n  });\n  it(\"rejects missing moov, empty or truncated mdat, bad lengths\", () => {\n    const missing = Uint8Array.from([...header,0,0,0,13,109,100,97,116,1,2,3,4,5]);\n    expect(validarVideoMp4(missing, \"incompleto.mp4\", \"video/mp4\")).toBe(false);\n    expect(validarVideoMp4(mp4().slice(0,-1), \"truncado.mp4\", \"video/mp4\")).toBe(false);\n    const empty = mp4(); empty.set([0,0,0,8],29);\n    expect(validarVideoMp4(empty, \"falso.mp4\", \"video/mp4\")).toBe(false);\n  });\n  it(\"rejects non-MP4 container brands and excessive size\", () => {\n    const other = mp4(); other.set([104,101,105,99], 8); other.set([109,105,102,49], 16);\n    expect(validarVideoMp4(other, \"falso.mp4\", \"video/mp4\")).toBe(false);\n    expect(validarVideoMp4(new Uint8Array(MAX_VIDEO_MATERIAL_BYTES + 1), \"grande.mp4\", \"video/mp4\")).toBe(false);\n  });\n});\n",
  "app/api/v1/ai/agents/[id]/materials/video/route.ts": "import { randomUUID } from \"node:crypto\";\nimport { execFile } from \"node:child_process\";\nimport { promisify } from \"node:util\";\nimport { mkdtemp, writeFile, rm } from \"node:fs/promises\";\nimport { tmpdir } from \"node:os\";\nimport { join } from \"node:path\";\nimport type { NextRequest } from \"next/server\";\nimport { requireSupportWrite } from \"@/lib/impersonate/support\";\nimport { resolveAuthDual, tetoDeEscritaDoToken } from \"@/lib/api/auth-dual\";\nimport { lerCorpoComTeto } from \"@/lib/api/corpo-com-teto\";\nimport { fail, ok } from \"@/lib/api/wrappers\";\nimport { createAdminClient } from \"@/lib/supabase/admin\";\nimport { audit } from \"@/lib/audit\";\nimport { BUCKET_DOS_MATERIAIS } from \"@/lib/materiais/materiais\";\nimport { MAX_VIDEO_MATERIAL_BYTES, validarVideoMp4 } from \"@/lib/materiais/video-mp4\";\n\nexport const dynamic = \"force-dynamic\";\nexport const runtime = \"nodejs\";\nconst UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;\n\nconst exec = promisify(execFile);\n\n/** Inspect a local file only. The standard Deskcomm app image already ships ffmpeg/ffprobe. */\nasync function videoDecodificavel(bytes: Uint8Array): Promise<boolean> {\n  const dir = await mkdtemp(join(tmpdir(), \"harvest-mp4-\"));\n  try {\n    const path = join(dir, \"material.mp4\");\n    await writeFile(path, bytes, { mode: 0o600 });\n    const { stdout } = await exec(\"ffprobe\", [\"-v\",\"error\",\"-protocol_whitelist\",\"file,pipe\",\"-select_streams\",\"v:0\",\"-show_entries\",\"stream=codec_name,codec_type,width,height\",\"-of\",\"json\",path], { timeout: 10000, maxBuffer: 65536 });\n    const parsed = JSON.parse(stdout) as { streams?: { codec_type?: string; codec_name?: string; width?: number; height?: number }[] };\n    return parsed.streams?.some(s => s.codec_type === \"video\" && !!s.codec_name && (s.width ?? 0) > 0 && (s.height ?? 0) > 0) === true;\n  } catch { return false; }\n  finally { await rm(dir, { recursive: true, force: true }); }\n}\n\n/** Manager/admin-only, same-organization, private storage, no automatic sending. */\nexport async function POST(req: NextRequest, { params }: { params: Promise<{ id: string }> }): Promise<Response> {\n  const supportDenied = await requireSupportWrite();\n  if (supportDenied) return supportDenied;\n  const requestId = randomUUID();\n  const authz = await resolveAuthDual(req, {\n    requestId, resource: \"ai_agents\", role: \"manager\", scope: \"config:write\", tokenRole: \"admin\",\n  });\n  if (!authz.ok) return authz.response;\n  const teto = await tetoDeEscritaDoToken(authz, \"ai_agents.material_video\", requestId);\n  if (teto) return teto;\n  const orgId = authz.organizationId;\n  const { id } = await params;\n  if (!UUID.test(id)) return fail(\"validation_failed\", \"Agente inválido.\", 422, { requestId });\n\n  const admin = createAdminClient();\n  const { data: agent, error: agentError } = await admin.from(\"ai_agents\").select(\"id\")\n    .eq(\"organization_id\", orgId).eq(\"id\", id).is(\"archived_at\", null).maybeSingle();\n  if (agentError) return fail(\"internal_error\", \"Erro ao consultar agente.\", 500, { requestId });\n  if (!agent) return fail(\"not_found\", \"Agente não encontrado.\", 404, { requestId });\n\n  const corpo = await lerCorpoComTeto(req, MAX_VIDEO_MATERIAL_BYTES + 1_048_576, {\n    requestId, idioma: authz.idioma, acimaDoTeto: \"O vídeo precisa ter até 16 MiB.\",\n  });\n  if (!corpo.ok) return corpo.response;\n  const form = await corpo.corpo.formData().catch(() => null);\n  const file = form?.get(\"file\");\n  const nome = form?.get(\"nome\");\n  const quando = form?.get(\"quando_enviar\") ?? \"\";\n  const legenda = form?.get(\"legenda\") ?? \"\";\n  if (!(file instanceof File) || typeof nome !== \"string\" || !nome.trim() || nome.trim().length > 200\n      || typeof quando !== \"string\" || quando.length > 500 || typeof legenda !== \"string\" || legenda.length > 1024) {\n    return fail(\"validation_failed\", \"Informe arquivo, nome e instrução de uso válidos.\", 422, { requestId });\n  }\n  if (file.size > MAX_VIDEO_MATERIAL_BYTES) return fail(\"payload_too_large\", \"O vídeo precisa ter até 16 MiB.\", 413, { requestId });\n  const bytes = new Uint8Array(await file.arrayBuffer());\n  if (!validarVideoMp4(bytes, file.name, file.type) || !(await videoDecodificavel(bytes))) return fail(\"unsupported_media_type\", \"O vídeo MP4 está incompleto, inválido ou sem faixa de vídeo.\", 415, { requestId });\n\n  // Path and material ID are generated on the server, never supplied by the requester.\n  const materialId = randomUUID();\n  const storagePath = orgId + \"/\" + materialId + \".mp4\";\n  const bucket = admin.storage.from(BUCKET_DOS_MATERIAIS);\n  const { error: uploadError } = await bucket.upload(storagePath, bytes, { contentType: \"video/mp4\", upsert: false });\n  if (uploadError) return fail(\"internal_error\", \"Não foi possível guardar o vídeo.\", 500, { requestId });\n\n  // Inactive until the native agent association is complete. Cleanup touches only this new object.\n  const rollback = async () => {\n    await admin.from(\"crm_materiais\").delete().eq(\"organization_id\", orgId).eq(\"id\", materialId);\n    await bucket.remove([storagePath]);\n  };\n  const { error: materialError } = await admin.from(\"crm_materiais\").insert({\n    id: materialId, organization_id: orgId, nome: nome.trim(), storage_path: storagePath,\n    mime: \"video/mp4\", tamanho: bytes.byteLength, quando_enviar: quando.trim(), legenda: legenda.trim(), ativo: false,\n  });\n  if (materialError) { await rollback(); return fail(\"internal_error\", \"Não foi possível cadastrar o vídeo.\", 500, { requestId }); }\n\n  const { error: linkError } = await admin.from(\"crm_materiais_do_agente\").insert({\n    organization_id: orgId, agent_id: id, material_id: materialId,\n  });\n  if (linkError) { await rollback(); return fail(\"internal_error\", \"Não foi possível vincular o vídeo.\", 500, { requestId }); }\n\n  const { data: activated, error: activateError } = await admin.from(\"crm_materiais\")\n    .update({ ativo: true }).eq(\"organization_id\", orgId).eq(\"id\", materialId).select(\"id\").maybeSingle();\n  if (activateError || !activated) { await rollback(); return fail(\"internal_error\", \"Não foi possível ativar o vídeo.\", 500, { requestId }); }\n  await audit({\n    organizationId: orgId, actorUserId: authz.actor.type === \"user\" ? authz.actor.id : null,\n    actorApiTokenId: authz.apiTokenId ?? null, action: \"ai_agent.updated\",\n    resourceType: \"ai_agent\", resourceId: id, requestId,\n    metadata: { change: \"material_video_linked\", material_id: materialId },\n  });\n  return ok({ id: materialId, nome: nome.trim(), mime: \"video/mp4\", tamanho: bytes.byteLength, agent_id: id }, { status: 201, requestId });\n}\n"
}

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
    for path,body in NEW_FILES.items():
        p=root/path
        if p.exists(): sys.exit("Novo arquivo já existe: "+path)
        staged[p]=body
    if args.apply:
        for p,body in staged.items():
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(body,encoding="utf-8")
    print(f"{len(CHANGES)} mudanças verificadas em {len(staged)} arquivos; "+("aplicadas" if args.apply else "simulação, nada gravado"))

if __name__ == "__main__": main()
