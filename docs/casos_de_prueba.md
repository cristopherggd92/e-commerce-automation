# Casos de prueba de API propuestos

Leyenda: ✅ automatizado en esta base · ⏳ propuesto para la siguiente iteración.
Prioridad: P1 = smoke/crítico, P2 = funcional, P3 = borde.

## 1. Autenticación (`auth/login`, `auth/register`)

| ID | Caso | Esperado | Prioridad | Estado |
|----|------|----------|-----------|--------|
| AUTH-01 | Login con credenciales válidas | 200, `message: "Login Successfully"`, `token` y `userId` presentes | P1 | ✅ |
| AUTH-02 | El token obtenido permite consumir un endpoint protegido | 200 | P1 | ✅ |
| AUTH-03 | Email no registrado | 4xx, sin token | P1 | ✅ |
| AUTH-04 | Password incorrecto para email válido | 4xx, sin token | P1 | ✅ |
| AUTH-05 | Email vacío / password vacío | 4xx, sin token | P2 | ✅ |
| AUTH-06 | Email con formato inválido | 4xx, sin token | P2 | ✅ |
| AUTH-07 | Endpoint protegido sin header `Authorization` | 401 | P1 | ✅ |
| AUTH-08 | Endpoint protegido con token inválido/alterado | 401/403 | P1 | ✅ |
| AUTH-09 | Registro de usuario nuevo con datos válidos (email único generado) | 201 | P2 | ⏳ |
| AUTH-10 | Registro con email ya existente | 4xx, mensaje de duplicado | P2 | ⏳ |
| AUTH-11 | Registro con password ≠ confirmPassword / campos obligatorios faltantes | 4xx | P3 | ⏳ |
| AUTH-12 | Tiempo de respuesta de login < umbral (p. ej. 3 s) | OK | P3 | ⏳ |

## 2. Productos (`product/get-all-products`, `product/get-product-detail/{id}`)

| ID | Caso | Esperado | Prioridad | Estado |
|----|------|----------|-----------|--------|
| PROD-01 | Listar todos los productos | 200, `count == len(data) > 0`, campos `_id/productName/productPrice` | P1 | ✅ |
| PROD-02 | Detalle de producto existente | 200, coincide con el listado | P2 | ✅ |
| PROD-03 | Búsqueda por nombre | El producto aparece en resultados | P2 | ✅ |
| PROD-04 | Detalle de id inexistente | 400/404 | P2 | ✅ |
| PROD-05 | Filtro por rango de precio (`minPrice`/`maxPrice`) | Todos los precios dentro del rango | P2 | ⏳ |
| PROD-06 | Filtro por categoría / subcategoría / `productFor` | Solo productos de esa categoría | P3 | ⏳ |
| PROD-07 | Búsqueda sin coincidencias | 200, lista vacía, `count: 0` | P3 | ⏳ |
| PROD-08 | Validación de contrato (JSON Schema) del producto | Cumple esquema | P2 | ⏳ |

## 3. Carrito (`user/add-to-cart`, `user/get-cart-products`, `user/get-cart-count`, `user/remove-from-cart`)

| ID | Caso | Esperado | Prioridad | Estado |
|----|------|----------|-----------|--------|
| CART-01 | Agregar producto → aparece en carrito → eliminar | 200 en cada paso | P1 | ✅ |
| CART-02 | Contador de carrito aumenta/disminuye correctamente | `count` acorde | P2 | ⏳ |
| CART-03 | Agregar el mismo producto dos veces | Comportamiento documentado (duplica o acumula) | P3 | ⏳ |
| CART-04 | Carrito vacío | Respuesta consistente (lista vacía / mensaje) | P3 | ⏳ |
| CART-05 | Agregar al carrito de **otro** `userId` con mi token | Rechazado (prueba de autorización/IDOR) | P2 | ⏳ |
| CART-06 | Agregar sin token | 401 | P2 | ⏳ |

## 4. Órdenes (`order/create-order`, `order/get-orders-for-customer`, `order/get-orders-details`, `order/delete-order`)

| ID | Caso | Esperado | Prioridad | Estado |
|----|------|----------|-----------|--------|
| ORD-01 | Crear orden con producto válido y país | 201, devuelve id de orden | P1 | ✅ |
| ORD-02 | La orden aparece en el historial del cliente | id presente | P1 | ✅ |
| ORD-03 | Detalle de orden coincide con el producto pedido | 200, mismo `productName` | P2 | ✅ |
| ORD-04 | Eliminar orden | 200, `Orders Deleted Successfully` | P2 | ✅ |
| ORD-05 | Crear orden con varios productos | N ids de orden | P2 | ⏳ |
| ORD-06 | Crear orden con producto inexistente / sin país / lista vacía | 4xx | P2 | ⏳ |
| ORD-07 | Ver detalle de orden de **otro** usuario | Rechazado (autorización) | P2 | ⏳ |
| ORD-08 | Flujo E2E por API: login → buscar producto → carrito → orden → validar → limpiar | Todo OK | P1 | ⏳ |

## Qué NO conviene automatizar por API aquí
- Validaciones puramente visuales (estilos, layout): van a la capa UI.
- Casos que dependen de envío real de emails o pagos externos: no existen en este backend dummy.
