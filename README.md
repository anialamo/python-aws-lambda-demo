# python-lab

CRUD de productos con Python, AWS Lambda, RDS MySQL y Secrets Manager.

Este README cubre solo la configuración necesaria para desplegar y probar la Lambda.

## Qué hay que tener en AWS

Región: `eu-west-3`

| Recurso | Nombre / valor |
|---|---|
| Lambda | `python-lab` |
| Runtime | Python 3.14 |
| Handler | `lambda_function.lambda_handler` |
| RDS MySQL | `python-lab` |
| Secret | `python-lab/mysql` |
| Tabla | `products` |

La Lambda lee el secret en cada conexión. Las credenciales de MySQL no van en el código.

## Secret de base de datos

En Secrets Manager, el secret `python-lab/mysql` tiene que ser un JSON con estas claves:

```json
{
  "host": "...",
  "username": "...",
  "password": "...",
  "dbname": "...",
  "port": 3306
}
```

Si falta alguna, la Lambda lanza `Missing database credential`.

## Permisos de la Lambda

El rol de ejecución necesita:

- `secretsmanager:GetSecretValue` sobre `python-lab/mysql`
- logs en CloudWatch
- si la Lambda está en VPC: permisos de red para crear ENIs (`AWSLambdaVPCAccessExecutionRole`)

## Red

RDS es privado. La Lambda tiene que estar en la misma VPC.

Además:

- el security group de RDS debe permitir el puerto `3306` desde el security group de la Lambda
- la Lambda en VPC necesita salida a Secrets Manager: NAT Gateway o VPC endpoint `com.amazonaws.eu-west-3.secretsmanager`

Si la Lambda se queda en `Getting database connection` y termina por timeout, casi siempre es red: no llega al secret o no llega a MySQL.

## Paquete de despliegue

La Lambda no incluye `pymysql` por defecto. Hay que meterlo en el zip junto al código:

```text
lambda_function.py
tools/
services/
pymysql/
```

`events/` no hace falta subirlo a Lambda. Sirve solo para las pruebas.

Dependencia local:

```bash
pip install -r requirements.txt
```

## Eventos de prueba

Están en `events/`. Cada fichero es un evento JSON para el botón **Test** de Lambda.

| Fichero | Acción |
|---|---|
| `events/get_products_list.json` | Lista productos |
| `events/get_product.json` | Obtiene un producto por `product_id` |
| `events/add_product.json` | Crea un producto |
| `events/edit_product.json` | Actualiza un producto |
| `events/delete_product.json` | Borra un producto por `product_id` |
| `events/invalid_action.json` | Acción no válida, debe devolver 400 |

Antes de probar `get_product`, `edit_product` y `delete_product`, cambia el `id` / `product_id` por uno que exista en la tabla.

Campos de producto:

- `name`: texto obligatorio
- `description`: texto o `null`
- `price`: número `>= 0`
- `stock`: entero `>= 0`
- `id`: obligatorio solo en `edit_product`

## Cómo lanzar una prueba

### En la consola

1. Abre Lambda → `python-lab` → **Test**
2. Crea un evento con el nombre de la acción, por ejemplo `get_products_list`
3. Pega el contenido del JSON de `events/`
4. Guarda y pulsa **Test**

### Con AWS CLI

```bash
aws login --profile python-lab
aws lambda invoke \
  --profile python-lab \
  --region eu-west-3 \
  --function-name python-lab \
  --cli-binary-format raw-in-base64-out \
  --payload file://events/get_products_list.json \
  response.json
```

La respuesta queda en `response.json`.

## Qué no hay que configurar en el código

No pongas host, usuario ni password de MySQL en el repositorio. Eso vive solo en el secret de AWS.
