// Gera tools/fixtures/convite/vetores.json com o SweepstakeCoder de cada versão do LottoExpert.
// Não roda no CI. Como compilar e rodar: regenerar.md, nesta pasta.
//
// Cada blob do SweepstakeCoder.kt é compilado à parte e carregado aqui num ClassLoader próprio (os
// blobs declaram as mesmas classes); por isso o acesso é por reflexão. O `esperado` sai do objeto
// que ENTROU no encoder, nunca da página. Só bolão inventado: o repositório é público.
//
// Uso: GeraVetoresKt <dir com classes/<blob8>/> <SweepstakeCoderTest.kt> <vetores.json> [--conferir]
//   sem --conferir: regera o arquivo; vetores `aparelho` já gravados são mantidos.
//   --conferir: não escreve; decodifica os tokens gravados e compara com o `esperado`.

import com.google.gson.GsonBuilder
import com.google.gson.JsonObject
import com.google.gson.JsonParser
import java.io.File
import java.lang.reflect.InvocationTargetException
import java.math.BigDecimal
import java.math.RoundingMode
import java.net.URLClassLoader
import java.util.Locale
import kotlin.random.Random

const val CODER = "app/src/main/java/br/com/ghfsoftware/lottoexpert/domain/model/SweepstakeCoder.kt"
const val TESTE = "app/src/test/java/br/com/ghfsoftware/lottoexpert/domain/model/SweepstakeCoderTest.kt"
const val PACOTE = "br.com.ghfsoftware.lottoexpert.domain.model"

/** `maxV2` = MAX_TICKETS do blob; null = blob que só emite v1. A primeira ref é a principal. */
class Blob(val sha: String, val caminho: String, val refs: List<String>, val maxV2: Int? = null) {
    val curto get() = sha.take(8)
}

val ANTIGO = Blob("d0ec1ab1bfc8dc8aa6b9d7300bf9c9cd5f0b2cb2", CODER, listOf("47e657546fc6a45e7ef12ea9b401577e2d456f9f"))
val COM_TAG = listOf(
    Blob(
        "b98bac4c68d17f8c544c1874c11d5b82169d6786", CODER,
        listOf("v2.00.07", "v1.17.00", "v1.16.06", "v1.15.01", "v1.14.15"),
    ),
    Blob("702fca121a816c1f8e1e9988803f2bf0c01b0c60", CODER, listOf("v2.01.01"), 115),
    Blob(
        "51af67895920d24b654bfba1afaa6f8ee034a6b9", CODER,
        listOf("v2.05.03", "v2.05.02", "v2.04.02", "v2.03.00", "v2.02.02", "v2.02.01"), 150,
    ),
    Blob(
        "bae4bf7f05168355c3493d4049b4aa544efdc098", CODER,
        listOf(
            "v2.08.00", "v2.07.00", "v2.06.00",
            "9458a18142df46e5cc20fbadbc829b15d4bafc2b", // 2.07.02, sem tag
            "4871e29a599242805768748bfc0dda3b3e5b47a7",
        ),
        150,
    ),
)
val ATUAL = COM_TAG.last()
/** O blob do teste do app, de onde sai o token artesanal. */
val ARTESANAL = Blob("a06a44482ef47ec79273c0d07156b302dbcaf570", TESTE, listOf("v2.08.00"))

data class Jogo(val n: String, val t: String? = null, val extra: String? = null)
data class Bolao(val n: String, val l: Int, val c: Int, val cost: Double, val s: Int, val t: List<Jogo>)

// ---------------------------------------------------------------- acesso ao codec por reflexão

class Codec(dir: File, val blob: Blob) {
    private val carregador: URLClassLoader
    private val bolao: Class<*>
    private val jogo: Class<*>?
    private val objeto: Any
    private val codec: Class<*>

    init {
        val classes = File(dir, blob.curto)
        check(classes.isDirectory) { "falta $classes: compile o blob ${blob.curto} antes" }
        carregador = URLClassLoader(arrayOf(classes.toURI().toURL()), Codec::class.java.classLoader)
        bolao = carregador.loadClass("$PACOTE.SharedSweepstake")
        jogo = runCatching { carregador.loadClass("$PACOTE.SharedTicket") }.getOrNull()
        check((jogo == null) == (blob === ANTIGO)) { "blob ${blob.curto}: SharedTicket inesperado" }
        codec = carregador.loadClass("$PACOTE.SweepstakeCoder")
        objeto = codec.getField("INSTANCE").get(null)
    }

    private fun paraApp(b: Bolao): Any {
        val jogos = b.t.map { j ->
            if (jogo == null) j.n
            else jogo.getConstructor(String::class.java, String::class.java, String::class.java)
                .newInstance(j.n, j.t, j.extra)
        }
        return bolao.getConstructor(
            String::class.java, Int::class.java, Int::class.java, Double::class.java, Int::class.java, List::class.java,
        ).newInstance(b.n, b.l, b.c, b.cost, b.s, jogos)
    }

    private fun doApp(o: Any): Bolao {
        fun campo(de: Any, nome: String): Any? =
            de.javaClass.getDeclaredField(nome).apply { isAccessible = true }.get(de)
        return Bolao(
            campo(o, "n") as String, campo(o, "l") as Int, campo(o, "c") as Int,
            campo(o, "cost") as Double, campo(o, "s") as Int,
            (campo(o, "t") as List<*>).map { j ->
                if (jogo == null) Jogo(j as String)
                else Jogo(campo(j!!, "n") as String, campo(j, "t") as String?, campo(j, "extra") as String?)
            },
        )
    }

    fun encode(b: Bolao): String = try {
        codec.getMethod("encode", bolao).invoke(objeto, paraApp(b)) as String
    } catch (e: InvocationTargetException) {
        throw e.targetException
    }

    fun decode(token: String): Bolao? =
        codec.getMethod("decode", String::class.java).invoke(objeto, token)?.let { doApp(it) }
}

// ---------------------------------------------------------------- casos

/** loteria -> (dezenas na cartela, dezenas por jogo) */
val LOTERIAS = mapOf(
    1 to (25 to 15), 2 to (60 to 6), 3 to (70 to 7), 4 to (80 to 5), 5 to (100 to 50),
    6 to (80 to 10), 7 to (50 to 6), 8 to (31 to 7), 9 to (50 to 6),
)

fun lista(dezenas: List<Int>) = dezenas.joinToString(",", "[", "]")

fun jogos(loteria: Int, quantos: Int, dezenas: Int = LOTERIAS.getValue(loteria).second): List<Jogo> {
    val sorte = Random(loteria * 1000 + quantos)
    val cartela = LOTERIAS.getValue(loteria).first
    return List(quantos) {
        // Super Sete: uma dezena em cada coluna de 10.
        val ds = if (loteria == 3) (0..6).map { it * 10 + sorte.nextInt(1, 11) }
        else (1..cartela).shuffled(sorte).take(dezenas).sorted()
        Jogo(lista(ds))
    }
}

/** `formato` é o que o caso EXIGE do encoder; saiu em outro, o gerador para. */
class Caso(val nome: String, val formato: String, val bolao: Bolao)

fun bolao(l: Int, t: List<Jogo>, n: String = "Teste do convite", c: Int = 3100, cost: Double = t.size * 3.0, s: Int = 20) =
    Bolao(n, l, c, cost, s, t)

/** Poucos jogos (até 100 dezenas) saem em v1; muitos, em v2. */
fun bordas(formato: String): List<Caso> {
    fun q(poucos: Int, muitos: Int) = if (formato == "v1") poucos else muitos
    val times = listOf("Flamengo", "Palmeiras", "Grêmio", "Bahia")
    return LOTERIAS.keys.map { Caso("loteria-$it", formato, bolao(it, jogos(it, q(1, 30)))) } + listOf(
        Caso("nome-acento-emoji", formato, bolao(2, jogos(2, q(2, 20)), n = "Bolão São João 🍀")),
        Caso("nome-html", formato, bolao(4, jogos(4, q(2, 30)), n = "<b>&\"")),
        Caso("milionaria-trevos", formato, bolao(9, jogos(9, q(3, 30)).mapIndexed { i, j -> j.copy(t = "[${1 + i % 3},${4 + i % 3}]") })),
        Caso("timemania-times", formato, bolao(6, jogos(6, q(5, 30)).mapIndexed { i, j -> j.copy(extra = times[i % times.size]) })),
        Caso("dia-de-sorte-marco", formato, bolao(8, jogos(8, q(3, 30)).map { it.copy(extra = "Março") })),
        Caso("lotomania-dezena-100", formato, bolao(5, List(q(1, 3)) { Jogo(lista((51..100).toList())) })),
        Caso("centavos-e-varint-de-2-bytes", formato, bolao(7, jogos(7, q(2, 30)), c = 2750, cost = 1234.56, s = 300)),
    )
}

fun casos(blob: Blob): List<Caso> {
    val max = blob.maxV2 ?: return bordas("v1")
    val r = Random(max)
    return bordas("v1") + bordas("v2") + listOf(
        Caso("fronteira-lotofacil-90", "v1", bolao(1, jogos(1, 6))),
        Caso("fronteira-lotofacil-105", "v2", bolao(1, jogos(1, 7))),
        Caso("fronteira-timemania-100", "v1", bolao(6, jogos(6, 10))),
        Caso("fronteira-timemania-101", "v2", bolao(6, jogos(6, 9) + jogos(6, 1, dezenas = 11))),
        Caso("maximo-lotomania-$max", "v2", bolao(5, jogos(5, max))),
        // Dezena 0 está fora da faixa (o "00" viaja como 100): o v2 não representa e o link sai em v1.
        Caso("maior-v1-lotomania-$max", "v1", bolao(5, List(max) { Jogo(lista(listOf(0) + (1..99).shuffled(r).take(49).sorted())) })),
    )
}

// ---------------------------------------------------------------- saída

fun esperado(b: Bolao) = JsonObject().apply {
    addProperty("l", b.l)
    addProperty("nome", b.n)
    addProperty("concurso", b.c.toString())
    addProperty("cotas", b.s.toString())
    addProperty("jogos", b.t.size.toString())
    val valor = BigDecimal.valueOf(b.cost).setScale(2, RoundingMode.UNNECESSARY)
    addProperty("valor", String.format(Locale.forLanguageTag("pt-BR"), "R$ %,.2f", valor))
}

fun vetor(id: String, caso: String, blob: Blob, formato: String, origem: String, token: String, b: Bolao) = JsonObject().apply {
    addProperty("id", id)
    addProperty("caso", caso)
    addProperty("ref", blob.refs.first())
    addProperty("blob", blob.sha)
    addProperty("formato", formato)
    addProperty("origem", origem)
    addProperty("token", token)
    add("esperado", esperado(b))
}

fun formatoDe(token: String) = if (token.startsWith("2.")) "v2" else "v1"

fun main(args: Array<String>) {
    val dir = File(args[0])
    val arquivo = File(args[2])
    val atual = Codec(dir, ATUAL)
    val codecs = (listOf(ANTIGO) + COM_TAG).associate { it.sha to Codec(dir, it) }
    val gravado = if (arquivo.exists()) JsonParser.parseString(arquivo.readText()).asJsonObject else null

    if ("--conferir" in args) {
        val vetores = checkNotNull(gravado) { "$arquivo não existe" }.getAsJsonArray("vetores").map { it.asJsonObject }
        check(vetores.isNotEmpty()) { "nenhum vetor em $arquivo" }
        for (v in vetores) {
            val id = v["id"].asString
            val token = v["token"].asString
            val sha = v["blob"].asString
            val leitores = listOfNotNull(codecs[sha], atual.takeIf { sha != ANTIGO.sha })
            check(leitores.isNotEmpty()) { "$id: ninguém lê o blob $sha" }
            for (c in leitores) {
                val lido = checkNotNull(c.decode(token)) { "$id: ${c.blob.curto} não lê o token" }
                check(esperado(lido) == v["esperado"]) { "$id: ${c.blob.curto} leu ${esperado(lido)}, esperado ${v["esperado"]}" }
            }
            check(formatoDe(token) == v["formato"].asString) { "$id: formato" }
        }
        println("conferidos ${vetores.size} vetores")
        return
    }

    val vetores = mutableListOf<JsonObject>()
    for (blob in COM_TAG) for (caso in casos(blob)) {
        val id = "${blob.curto}-${caso.formato}-${caso.nome}"
        val token = codecs.getValue(blob.sha).encode(caso.bolao)
        check(formatoDe(token) == caso.formato) { "$id: o app emitiu ${formatoDe(token)}" }
        check(codecs.getValue(blob.sha).decode(token) == caso.bolao) { "$id: o próprio blob não devolve o mesmo bolão" }
        check(atual.decode(token) == caso.bolao) { "$id: o app de hoje (${ATUAL.curto}) não devolve o mesmo bolão" }
        vetores += vetor(id, caso.nome, blob, caso.formato, "jvm", token, caso.bolao)
    }

    // Blob sem tag: `t` é lista de texto, que o app de hoje não lê (a página lê).
    val antigo = bolao(2, jogos(2, 2))
    val tokenAntigo = codecs.getValue(ANTIGO.sha).encode(antigo)
    check(codecs.getValue(ANTIGO.sha).decode(tokenAntigo) == antigo) { "d0ec1ab1 não devolve o mesmo bolão" }
    check(atual.decode(tokenAntigo) == null) { "o app de hoje passou a ler o d0ec1ab1: reveja este caso" }
    vetores += vetor("${ANTIGO.curto}-v1-lista-de-texto", "lista-de-texto", ANTIGO, "v1", "jvm", tokenAntigo, antigo)

    // Token do teste do app, copiado do fonte; o `esperado` é o que o app lê dele.
    val literal = Regex("val legacy = \"([^\"]+)\" \\+\\s*\"([^\"]+)\"").find(File(args[1]).readText())
    val artesanal = checkNotNull(literal) { "não achei `val legacy` em ${args[1]}" }.destructured.let { (a, b) -> a + b }
    val lido = checkNotNull(atual.decode(artesanal)) { "o app de hoje não lê o token artesanal" }
    vetores += vetor("artesanal-v1-teste-do-app", "teste-do-app", ARTESANAL, "v1", "artesanal", artesanal, lido)

    gravado?.getAsJsonArray("vetores")?.map { it.asJsonObject }?.filter { it["origem"].asString == "aparelho" }
        ?.let { vetores += it }

    val saida = JsonObject().apply {
        addProperty("leia", "Gerado por GeraVetores.kt (regenerar.md). Só bolão inventado, nunca link real de alguém.")
        addProperty("aparelho", gravado?.get("aparelho")?.asString ?: "pendente")
        add("blobs", GsonBuilder().create().toJsonTree(
            (listOf(ANTIGO) + COM_TAG + ARTESANAL).associate { it.sha to mapOf("caminho" to it.caminho, "refs" to it.refs) },
        ))
        add("vetores", GsonBuilder().create().toJsonTree(vetores))
    }
    arquivo.writeText(GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create().toJson(saida) + "\n")
    println("gravados ${vetores.size} vetores em $arquivo")
}
