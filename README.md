# Ahorcado

Juego clásico del ahorcado creado con Python y ejecutado desde la terminal.

El programa elige una palabra al azar y el jugador debe descubrirla indicando una letra en cada turno.

## Características

- Palabra elegida aleatoriamente.
- Representación de la palabra con letras descubiertas y guiones.
- Dibujo del ahorcado que avanza con cada fallo.
- Se permiten hasta 6 fallos.
- Avisos para letras vacías, palabras, caracteres no alfabéticos y letras repetidas.
- Mensajes de victoria y derrota.

## Requisitos

- Tener Python 3 instalado.
- Utilizar una terminal compatible con Python.

Puedes comprobar la instalación de Python con:

```bash
python --version
```

## Instalación

Clona el repositorio y entra en la carpeta del proyecto:

```bash
git clone <https://github.com/akkavirux/ahorcado.git>
cd ahorcado
```

También puedes descargar el proyecto desde GitHub como archivo ZIP y extraerlo en tu ordenador.

## Ejecución

Desde la carpeta del proyecto, ejecuta:

```bash
python main.py
```

El programa solicitará una letra por turno:

```text
Mete una letra: a
```

Ganarás al descubrir todas las letras antes de alcanzar los 6 fallos.

## Archivos del proyecto

- `main.py`: contiene la lógica principal del juego.
- `palabras.py`: contiene la lista de palabras y la función que selecciona una al azar.
- `dibujos.py`: contiene las distintas etapas del dibujo del ahorcado.

## Próximas mejoras

- Crear una interfaz gráfica.
- Añadir más palabras y categorías.
- Permitir reiniciar o jugar varias partidas seguidas.
- Añadir dificultad y niveles.
- Mejorar el control de tildes y letras especiales.
- Añadir estadísticas de partidas ganadas y perdidas.

## Autor

- Víctor García
- [Perfil de GitHub](<https://github.com/akkavirux>)

## Contribuciones

Las ayudas y mejoras son bienvenidas. Puedes aportar una idea creando un issue o enviando una pull request.

1. Haz un fork del proyecto.
2. Crea una rama para tu cambio.
3. Realiza los cambios y haz las pruebas necesarias.
4. Envía una pull request explicando qué has añadido o corregido.
