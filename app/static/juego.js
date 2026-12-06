// Tablero de Memoria de parejas. El navegador solo muestra cartas y envía resultados:
// el servidor decide qué parejas hay en el tablero y guarda los fallos y el intento.

const contenedor = document.getElementById("juego");
const actividadId = Number(contenedor.dataset.actividad);
const tablero = document.getElementById("tablero");
const estado = document.getElementById("estado");
const final = document.getElementById("final");
const resultado = document.getElementById("resultado");

const PAUSA_MS = 900;
let cartas = [];
let volteadas = [];
let bloqueado = false;
let parejasDescubiertas = 0;
let aciertosPrimerIntento = 0;
let totalParejas = 0;
let inicio = 0;

function mezclar(lista) {
  for (let i = lista.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [lista[i], lista[j]] = [lista[j], lista[i]];
  }
  return lista;
}

async function enviar(url, datos) {
  const respuesta = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(datos),
  });
  if (respuesta.status === 401) {
    window.location.href = "/entrar";
    throw new Error("Sesión terminada");
  }
  if (!respuesta.ok) throw new Error(`Error ${respuesta.status}`);
  return respuesta.json();
}

function registrarResultado(preguntaId, primerIntento) {
  return enviar("/api/memoria/resultado", {
    pregunta_id: preguntaId,
    primer_intento: primerIntento,
  }).catch((error) => console.error(error));
}

function crearCarta(datos) {
  const boton = document.createElement("button");
  boton.type = "button";
  boton.className = `carta carta-${datos.tipo === "enunciado" ? "pregunta" : "respuesta"}`;
  boton.setAttribute("aria-label", "Carta boca abajo");
  const dorso = document.createElement("span");
  dorso.className = "cara dorso";
  const frente = document.createElement("span");
  frente.className = "cara frente";
  frente.textContent = datos.texto;
  frente.setAttribute("aria-hidden", "true");
  boton.append(dorso, frente);
  const carta = { ...datos, boton, descubierta: false, fallada: false };
  boton.addEventListener("click", () => voltear(carta));
  return carta;
}

function mostrar(carta) {
  carta.boton.classList.add("carta-visible");
  carta.boton.setAttribute("aria-label", carta.texto);
}

function ocultar(carta) {
  carta.boton.classList.remove("carta-visible", "carta-fallo");
  carta.boton.setAttribute("aria-label", "Carta boca abajo");
}

function voltear(carta) {
  if (bloqueado || carta.descubierta || volteadas.includes(carta)) return;
  mostrar(carta);
  volteadas.push(carta);
  if (volteadas.length === 2) comprobar();
}

function comprobar() {
  const [a, b] = volteadas;
  volteadas = [];
  const esPareja = a.preguntaId === b.preguntaId && a.tipo !== b.tipo;

  if (esPareja) {
    a.descubierta = b.descubierta = true;
    a.boton.classList.add("carta-acierto");
    b.boton.classList.add("carta-acierto");
    a.boton.disabled = b.boton.disabled = true;
    parejasDescubiertas += 1;
    const alPrimerIntento = !a.fallada && !b.fallada;
    if (alPrimerIntento) {
      aciertosPrimerIntento += 1;
      registrarResultado(a.preguntaId, true);
    }
    estado.textContent = alPrimerIntento ? "¡Muy bien!" : "¡Pareja encontrada!";
    if (parejasDescubiertas === totalParejas) terminar();
    return;
  }

  // Cada carta que no forma pareja suma un fallo a su pregunta.
  a.fallada = b.fallada = true;
  estado.textContent = "Esas cartas no son pareja. ¡Inténtalo de nuevo!";
  bloqueado = true;
  registrarResultado(a.preguntaId, false);
  if (b.preguntaId !== a.preguntaId) registrarResultado(b.preguntaId, false);
  a.boton.classList.add("carta-fallo");
  b.boton.classList.add("carta-fallo");
  setTimeout(() => {
    ocultar(a);
    ocultar(b);
    bloqueado = false;
  }, PAUSA_MS);
}

async function terminar() {
  const duracion = Math.round((Date.now() - inicio) / 1000);
  estado.textContent = "¡Encontraste todas las parejas!";
  try {
    await enviar("/api/intentos", {
      actividad_id: actividadId,
      aciertos: aciertosPrimerIntento,
      total: totalParejas,
      duracion_segundos: duracion,
    });
    resultado.textContent =
      `Descubriste ${aciertosPrimerIntento} de ${totalParejas} parejas al primer intento ` +
      `en ${duracion} segundos.`;
  } catch (error) {
    console.error(error);
    resultado.textContent = "No pudimos guardar tu resultado. Avísale a tu docente.";
  }
  final.hidden = false;
}

async function iniciar() {
  const respuesta = await fetch(`/api/actividades/${actividadId}/tablero`);
  if (respuesta.status === 401) {
    window.location.href = "/entrar";
    return;
  }
  if (!respuesta.ok) {
    estado.textContent = "No se pudo cargar el tablero.";
    return;
  }
  const { parejas } = await respuesta.json();
  totalParejas = parejas.length;
  cartas = mezclar(
    parejas.flatMap((pareja) => [
      crearCarta({ preguntaId: pareja.pregunta_id, tipo: "enunciado", texto: pareja.enunciado }),
      crearCarta({ preguntaId: pareja.pregunta_id, tipo: "respuesta", texto: pareja.respuesta }),
    ])
  );
  cartas.forEach((carta) => tablero.appendChild(carta.boton));
  estado.textContent = `Encuentra las ${totalParejas} parejas.`;
  inicio = Date.now();
}

iniciar().catch((error) => {
  console.error(error);
  estado.textContent = "No se pudo cargar el tablero.";
});
