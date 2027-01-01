---
weight: 1000
title: "1.10 - API abiertas para el hardware"
description: "Criterio 1.10 del RGESN: por qué documentar y abrir las API de los objetos conectados y los periféricos para evitar que un hardware funcional quede inutilizable si se abandona su software."
icon: "api"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Se basa el servicio digital en API documentadas y abiertas para interactuar con el hardware?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.10 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no se basa en un objeto conectado ni en un periférico |
| **Perfiles implicados** | Responsable de TI, Desarrollador, Arquitecto de sistemas |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.10/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Un objeto conectado o un periférico interactúa con su entorno mediante **API** (interfaces de acceso destinadas a los programas), a las que se suele llamar a través de un programa («controlador» o «**driver**») o de una aplicación en un smartphone.

- Cuando estas API **no son abiertas**, a menudo es imposible prolongar la vida útil del objeto más allá de la de la aplicación o el controlador diseñado inicialmente para el objeto: si se **abandona** este software, un objeto o un periférico perfectamente funcional queda **inutilizable**.
- Cuando las API son **abiertas** (documentadas y de uso libre), un desarrollador externo puede desarrollar una **aplicación alternativa** y prolongar la vida del objeto o del periférico.

El software libre permite paliar esta obsolescencia siempre que las API y los formatos estén documentados y sean abiertos, única forma de que desarrolladores externos de software desarrollen alternativas para que estos objetos o periféricos sigan siendo utilizables a lo largo del tiempo. Esto permite también que el objeto conectado o el periférico funcione en sistemas operativos no admitidos por el diseñador del hardware.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Si el software/controlador está asociado a un equipo, dispositivo o periférico, el diseñador debe proporcionar **API abiertas y documentadas**, para que se puedan utilizar otros servicios digitales alternativos en el aparato en caso de **fallo o abandono del software**, con el fin de **prolongar la vida** del objeto o del periférico.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Si el servicio digital se basa en el uso de un dispositivo, equipo o aparato, el proveedor debe poner a disposición las **API necesarias para el funcionamiento** del objeto conectado. Las API del periférico deben estar **documentadas y ser de uso libre**, para que se pueda crear un programa o controlador alternativo que prolongue la vida útil del objeto o del periférico.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Arquitecto de sistemas

**1. Ofrecer una API local**, en la red del usuario, además de la nube del fabricante: el objeto sigue siendo utilizable si se cierran los servidores. Los altavoces SoundTouch de Bose son un ejemplo: responden a comandos HTTP en el puerto 8090, y la aplicación los controla en local desde el fin de la nube, el 6 de mayo de 2026 ([Bose](https://www.bose.com/soundtouch-end-of-life)).

**2. Anunciar el objeto en la red** con un protocolo de descubrimiento estándar, mDNS y DNS-SD, en lugar de un mecanismo propio del fabricante. Un software de terceros lo encuentra entonces sin configuración; en Linux, para comprobarlo:

```sh
avahi-browse -rt _http._tcp
```

La primera documentación de la API de Bose, publicada el 7 de enero de 2026, no describía el descubrimiento de los altavoces. La versión 1.1 del 1 de abril lo añadió ([SoundTouch Web API](https://assets.bosecreative.com/m/496577402d128874/original/SoundTouch-Web-API.pdf)).

**3. Describir la API en un formato estándar.** Un archivo [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0.html), legible por las personas y por las herramientas, basta para generar documentación y clientes. Ejemplo para un termostato:

```yaml
openapi: 3.1.0
info:
  title: API local del termostato
  version: 1.0.0
  license: { name: Licence Ouverte 2.0, identifier: etalab-2.0 }
servers:
  - url: http://termostato.local:8080/api/v1
paths:
  /consigne:
    get:
      summary: Leer la temperatura de consigna
      responses:
        "200":
          description: Consigna en grados Celsius
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Consigne" }
    put:
      summary: Modificar la consigna
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Consigne" }
      responses:
        "204": { description: Consigna guardada }
  /mesures:
    get:
      summary: Exportar el historial de lecturas
      responses:
        "200":
          description: Una línea por lectura
          content:
            text/csv:
              schema: { type: string }
components:
  schemas:
    Consigne:
      type: object
      required: [celsius]
      properties:
        celsius: { type: number, minimum: 5, maximum: 30 }
```

Con una licencia abierta, esta descripción se puede reutilizar libremente, por ejemplo para generar un cliente. La exportación en CSV responde a la exigencia del Reglamento de Datos de un formato estructurado, de uso común y legible por máquina (pestaña [«Reglamento de Datos (UE)»](#sources-data-act-ue)).

**4. Prever el fin del soporte** desde el diseño (véase el [criterio 3.4](../../architecture/3-4_mises-a-jour-correctives/)): una última versión del software que active el modo local y, si es posible, autorice la instalación de un firmware libre. Bose publicó su API y actualizó su aplicación antes del cierre, pero sus altavoces ya no reciben actualizaciones de seguridad.

**5. Documentar** en la declaración de ecodiseño: la dirección de la documentación de la API, su licencia, lo que funciona sin la nube del fabricante y el plan de fin de soporte.

{{% /tab %}}

{{% tab tabName="Herramientas y casos concretos" id="Outils & cas concrets" %}}

Perfiles implicados: Desarrollador, Arquitecto de sistemas

Cuando el fabricante no ofrece una API abierta, el ecosistema del **firmware libre** permite a veces recuperar el control: [**Tasmota**](https://tasmota.github.io/docs/) (creado por Theo Arends) es un firmware de código abierto que sustituye el firmware propietario de miles de enchufes e interruptores conectados por wifi (a menudo basados en chips Tuya), para que se comuniquen en **local**, sin depender de la nube del fabricante. [**Home Assistant**](https://www.home-assistant.io/), centro de domótica de código abierto, agrupa después estos aparatos (mediante Tasmota, [ESPHome](https://esphome.io/) o integraciones de terceros) en una interfaz única y duradera.

Conviene matizar, sin embargo: desde 2022, varios fabricantes han **sustituido el ESP8266** por otros chips (Beken BK7231, Realtek RTL8720), que Tasmota no admite. Algunos firmwares libres como OpenBeken los gestionan, pero la operación es más delicada. El firmware libre sigue siendo, pues, una **solución provisional**, no un sustituto de una verdadera apertura de las API desde el diseño, la que persigue este criterio 1.10.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="Reglamento de Datos (UE)" id="Data Act (UE)" %}}

Perfiles implicados: Responsable de TI, Arquitecto de sistemas

Para los objetos conectados, este criterio coincide en parte con una **obligación legal europea**: el Reglamento de Datos trata del acceso a los datos, no de la apertura de las API de control ni de los controladores. El [Reglamento europeo de Datos (Data Act)](https://digital-strategy.ec.europa.eu/es/policies/data-act), aplicable desde el **12 de septiembre de 2025**, obliga a los fabricantes y proveedores de servicios conectados a que los datos generados por un objeto conectado sean **directamente accesibles** para el usuario y para terceros, en un **formato estructurado, de uso común y legible por máquina** (JSON, XML o CSV, por ejemplo), lo que a menudo pasa por una **API documentada**.

Los objetos conectados y los servicios asociados comercializados desde el **12 de septiembre de 2026** deben además estar diseñados para que estos datos sean accesibles por defecto (artículo 3 del reglamento): una obligación que afecta directamente a los fabricantes de objetos conectados, a los editores de software y a los integradores. La obligación se refiere a los datos puestos a disposición de los usuarios y de terceros, **no** a los formatos internos del producto.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

El sector de la domótica para el gran público documenta, por desgracia en abundancia, la situación que este criterio busca evitar: objetos **con hardware funcional que quedan inutilizables** por el cierre de una API o de un servicio en la nube propietario ([How-To Geek](https://www.howtogeek.com/smart-home-brands-that-bricked-products/)):

- **Revolv**: comprado por Google/Nest en 2014, el centro de domótica, vendido con la promesa de un uso «de por vida», vio cerrar sus servidores ya en 2016, lo que dejó inertes todos los aparatos de la noche a la mañana.
- **Insteon**: a mediados de abril de 2022, la empresa cerró sus servidores en la nube sin avisar a sus clientes, algunos de los cuales habían invertido varios cientos o incluso miles de dólares en su instalación. Un grupo de usuarios compró la empresa en junio y restableció el servicio en octubre de 2022 ([Wikipedia](https://es.wikipedia.org/wiki/Insteon)).
- **Wink**: pasó en 2020 a una suscripción mensual de pago para conservar el acceso a funcionalidades (entre ellas la API) antes incluidas de forma gratuita: sin cerrar el servicio, pero haciéndolo inaccesible para quien se niega a pagar.

Por el contrario, un firmware libre instalado a tiempo mantiene estos aparatos utilizables sin la nube del fabricante (véase [«Herramientas y casos concretos»](#complement-outils-cas-concrets)).

Este riesgo no se limita a la domótica: dos ejemplos en otras categorías de hardware:

- **Cascos de realidad virtual**: con la actualización Windows 11 24H2 (2024), Microsoft **retiró del sistema el portal Windows Mixed Reality**, lo que dejó inoperativos todos los cascos que dependían de él, entre ellos el **HP Reverb G2**, salvo que se siga bloqueado en una versión anterior de Windows. Un controlador no oficial, [**Oasis**](https://www.heise.de/en/news/HP-Reverb-G2-Co-New-driver-makes-Windows-VR-glasses-usable-again-10511180.html), desarrollado por un antiguo miembro del equipo Mixed Reality de Microsoft, se apoya directamente en SteamVR (sin depender del portal suprimido) para devolver la vida a estos cascos. Funciona con las tarjetas gráficas Nvidia y, en Windows 11 24H2 o más reciente, con las tarjetas AMD recientes (RX 5000 y superiores); las tarjetas Intel siguen sin solución ([página de Oasis en Steam](https://store.steampowered.com/app/3824490/Oasis_Driver_for_Windows_Mixed_Reality)).
- **Altavoces conectados**: hasta marzo de 2020, Sonos ofrecía un 30 % de descuento en un modelo nuevo a quien activara, en su altavoz antiguo, un [«{{< lang en >}}Recycle Mode{{< /lang >}}»](https://www.digitalmusicnews.com/2020/03/06/sonos-scraps-recycle-mode/) que lo dejaba inutilizable al cabo de 30 días. La marca lo eliminó tras la polémica: un caso de obsolescencia organizada por el propio fabricante, y no sufrida.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de TI, Desarrollador

- el [criterio 1.9](../1-9_technologies-standard/) (tecnologías estándar): interfaces estándar, utilizables por otro software;
- el [criterio 3.4](../../architecture/3-4_mises-a-jour-correctives/) (actualizaciones correctivas de los equipos): un hardware documentado puede seguir actualizándose;
- el [criterio 2.2](../../specifications/2-2_anciens-terminaux/) (dispositivos antiguos): la misma voluntad de prolongar la vida del hardware;
- el [criterio 1.8](../1-8_efforts-open-source/) (código abierto): el código que controla el hardware puede publicarse.

{{% /tab %}}
{{< /tabs >}}
