# Regenerar os vetores do convite

`vetores.json` são tokens emitidos pelo `SweepstakeCoder.kt` de cada versão do LottoExpert que já
compartilhou bolão; `tools/test_convite.mjs` (`npm run test:convite`) os abre na página publicada.
O gerador (`GeraVetores.kt`) não roda no CI. Regenera-se quando o app ganha um blob novo do codec.

Regras:

- Vetor válido é o que o código do app emite. Não se reimplementa o encoder aqui.
- Só bolão inventado: este repositório é público. Nunca um link real de alguém.
- Nada se escreve em `../lotto-expert`: o código sai por `git archive` para fora dos dois repositórios.
- Regerar não compara bytes do token (o deflate e o cabeçalho gzip mudam entre JVMs e no Android):
  compara o conteúdo decodificado (`--conferir`).

## Ferramentas

| O quê | Versão | sha256 |
|---|---|---|
| `kotlin-compiler-2.4.21.zip` (release JetBrains/kotlin `v2.4.21`, a versão do app) | 2.4.21 | `7cc140e76daf416a0424a5557f99afd7ca89ebd463ea1101261e3e01c33e75cd` |
| `gson-2.13.1.jar` (Maven Central) | 2.13.1 | `94855942d4992f112946d3de1c334e709237b8126d8130bf07807c018a4a2120` |

Java 17 ou mais novo (gerado com o OpenJDK 25.0.5.1).

## Passos

Na raiz deste repositório, com `T` numa pasta temporária vazia:

```bash
set -euo pipefail
SITE=$PWD; APP=$(realpath ../lotto-expert); T=$(mktemp -d)
FIX=$SITE/tools/fixtures/convite
PKG=br/com/ghfsoftware/lottoexpert
MAIN=app/src/main/java/$PKG/domain
TESTE=app/src/test/java/$PKG/domain/model/SweepstakeCoderTest.kt

# 1. Ferramentas, conferidas antes de usar.
cd "$T"
curl -sSfLO https://github.com/JetBrains/kotlin/releases/download/v2.4.21/kotlin-compiler-2.4.21.zip
curl -sSfLO https://repo1.maven.org/maven2/com/google/code/gson/gson/2.13.1/gson-2.13.1.jar
sha256sum -c - <<'FIM'
7cc140e76daf416a0424a5557f99afd7ca89ebd463ea1101261e3e01c33e75cd  kotlin-compiler-2.4.21.zip
94855942d4992f112946d3de1c334e709237b8126d8130bf07807c018a4a2120  gson-2.13.1.jar
FIM
unzip -q kotlin-compiler-2.4.21.zip
KOTLINC=$T/kotlinc/bin/kotlinc; GSON=$T/gson-2.13.1.jar

# 2. Substituto de android.util.Base64, só para d0ec1ab1 e b98bac4c (os outros usam java.util.Base64).
mkdir -p stub
cat > stub/Base64.kt <<'FIM'
package android.util

object Base64 {
    const val NO_PADDING = 1
    const val NO_WRAP = 2
    const val URL_SAFE = 8

    @JvmStatic
    fun encodeToString(dados: ByteArray, flags: Int): String {
        require(flags == URL_SAFE or NO_WRAP or NO_PADDING) { "flags $flags" }
        return java.util.Base64.getUrlEncoder().withoutPadding().encodeToString(dados)
    }

    @JvmStatic
    fun decode(texto: String, flags: Int): ByteArray {
        require(flags == URL_SAFE) { "flags $flags" }
        return java.util.Base64.getUrlDecoder().decode(texto)
    }
}
FIM

# 3. Um diretório de classes por blob. O ref é o principal do blob (primeiro da lista em GeraVetores.kt).
compila() { # <ref> <blob8> <caminhos extras do app…>
  local ref=$1 blob=$2; shift 2
  [ "$(git -C "$APP" rev-parse "$ref:$MAIN/model/SweepstakeCoder.kt" | cut -c1-8)" = "$blob" ]
  mkdir -p "src/$blob" "classes/$blob"
  git -C "$APP" archive "$ref" "$MAIN/model/SweepstakeCoder.kt" "$@" | tar -x -C "src/$blob"
  local stub=()
  grep -q 'import android.util.Base64' "src/$blob/$MAIN/model/SweepstakeCoder.kt" && stub=(stub/Base64.kt)
  find "src/$blob" -name '*.kt' -print0 | xargs -0 "$KOTLINC" -nowarn -cp "$GSON" -d "classes/$blob" "${stub[@]}"
}
compila 47e657546fc6a45e7ef12ea9b401577e2d456f9f d0ec1ab1
compila v2.00.07 b98bac4c
for par in v2.01.01:702fca12 v2.05.03:51af6789 v2.08.00:bae4bf7f; do
  compila "${par%:*}" "${par#*:}" "$MAIN/strategy" "$MAIN/model/LotteryConfig.kt"
done
mkdir -p teste && git -C "$APP" archive v2.08.00 "$TESTE" | tar -x -C teste

# 4. Gerador: gera e confere (o app lê de cada token gravado o mesmo que está em `esperado`).
"$KOTLINC" -cp "$GSON" -d gerador "$FIX/GeraVetores.kt"
gera() { java -Dfile.encoding=UTF-8 -cp "gerador:$GSON:$T/kotlinc/lib/kotlin-stdlib.jar" GeraVetoresKt classes "teste/$TESTE" "$FIX/vetores.json" "$@"; }
gera
gera --conferir

# 5. Cada blob gravado é mesmo o da ref, no repositório do app.
node -e '
const { blobs } = JSON.parse(require("fs").readFileSync(process.argv[1], "utf8"));
for (const [sha, { caminho, refs }] of Object.entries(blobs)) for (const r of refs) console.log(sha, r + ":" + caminho);
' "$FIX/vetores.json" | while read -r sha alvo; do
  [ "$(git -C "$APP" rev-parse "$alvo")" = "$sha" ] && echo "ok $sha $alvo" || { echo "DIVERGE $alvo"; exit 1; }
done
```

Depois: `npm run build && npm run test:convite`. Blob novo do codec entra na lista `COM_TAG` de
`GeraVetores.kt`, no passo 3 e na tabela `BLOBS` de `tools/test_convite.mjs`.

## Tokens de aparelho

A JVM não prova o deflate do Android nem o R8; dois tokens gerados num aparelho fecham isso (v1 e v2,
bolão inventado). O vetor é acrescentado à mão no fim de `vetores`, com `origem: "aparelho"`,
`caso: "aparelho"`, a `ref` e o `blob` da versão do app instalada e o `esperado` copiado do que o
**app** mostra (nunca da página); e o campo `aparelho` do arquivo passa de `pendente` a `presente`. O
passo 4 mantém esses vetores ao regerar, e o `--conferir` os lê com o codec.
