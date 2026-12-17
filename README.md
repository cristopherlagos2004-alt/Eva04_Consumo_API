# Proyecto: API JSONPlaceholder

Aplicación de consola en Python que consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba. Permite consultar, crear, actualizar y eliminar registros de seis recursos: `posts`, `comments`, `albums`, `photos`, `todos` y `users`.

**Autor:** Cristopher Lagos · TI3021 Programación Orientada a Objeto Seguro · Evaluación 04

**Proyecto base:** [baileytorch/IEC_N2_C2_API](https://github.com/baileytorch/IEC_N2_C2_API). El recurso `posts` viene de esa base y sirvió de modelo para los otros cinco.

## Ejecutar la aplicación

Se requiere Python y conexión a internet. Desde la carpeta del proyecto:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Uso

El menú principal muestra los seis recursos y la opción 7 para salir. Todos los recursos tienen el mismo submenú:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todos los registros. |
| 2 | GET | Solicita un ID y muestra ese registro. |
| 3 | POST | Solicita los datos y crea un registro. |
| 4 | PUT | Solicita un ID y los datos nuevos, y actualiza ese registro. |
| 5 | DELETE | Solicita un ID y elimina ese registro. |
| 6 | — | Regresa al menú principal. |

JSONPlaceholder simula POST, PUT y DELETE: responde como si el cambio se hubiera hecho, pero no lo guarda. Por eso, un registro recién creado no aparece en las consultas.

## Recursos

| Recurso | Ruta | ID válidos | Campos |
| --- | --- | --- | --- |
| `posts` | `/posts` | 1 a 100 | `userId`, `id`, `title`, `body` |
| `comments` | `/comments` | 1 a 500 | `postId`, `id`, `name`, `email`, `body` |
| `albums` | `/albums` | 1 a 100 | `userId`, `id`, `title` |
| `photos` | `/photos` | 1 a 5000 | `albumId`, `id`, `title`, `url`, `thumbnailUrl` |
| `todos` | `/todos` | 1 a 200 | `userId`, `id`, `title`, `completed` |
| `users` | `/users` | 1 a 10 | `id`, `name`, `username`, `email`, `address`, `phone`, `website`, `company` |

- En `todos`, `completed` es un valor booleano: se solicita como s/n, se envía como `true` o `false` y se muestra como Sí o No.
- En `users`, `address` y `company` son objetos anidados. La consulta general muestra un resumen y la consulta por ID muestra todos sus campos.
- Las consultas generales de `comments` (500 registros) y `photos` (5.000) son largas. La terminal de Visual Studio Code guarda 1.000 líneas, así que solo se ven los últimos registros y el total. Para revisarlos todos, se puede aumentar `terminal.integrated.scrollback` en la configuración.

## Estructura del proyecto

| Carpeta o archivo | Responsabilidad |
| --- | --- |
| `auxiliares/` | Definiciones y funciones de ayuda: URL, opciones del menú, límites de los ID y revisión de las respuestas HTTP. |
| `negocio/` | Un módulo por recurso, que envía las solicitudes HTTP y procesa las respuestas. |
| `presentación/` | Menús, solicitud y validación de datos, y un módulo por recurso que muestra los resultados. |
| `main.py` | Inicia la aplicación. |

Por ejemplo, al crear un álbum:

1. `menu_api.py` llama a `crear_album()`.
2. `crear_album()`, en `presentacion_albums.py`, solicita y valida los datos.
3. `post_albums()`, en `negocio_albums.py`, arma el JSON, lo envía con POST y revisa el código HTTP.
4. `crear_album()` muestra en una tabla el álbum que devolvió la API.

## Validaciones y errores

| Situación | Qué hace la aplicación |
| --- | --- |
| Dato vacío | Avisa que es obligatorio y vuelve a preguntar. |
| ID no numérico o fuera de rango | Avisa y vuelve a preguntar, sin enviar la solicitud. |
| Correo, URL, coordenada o respuesta s/n no válida | Muestra un ejemplo o el rango esperado y vuelve a preguntar. |
| Opción de menú no válida | Avisa y vuelve a mostrar el menú. |
| Respuesta con código 2xx | Informa el éxito y muestra el registro. |
| Respuesta con otro código | Explica el error y muestra el código HTTP. |
| Sin conexión, o más de 10 segundos sin respuesta | Avisa y regresa al submenú. |

Las validaciones de datos corresponden a los cinco recursos agregados; `posts` conserva las del proyecto base.
