---
weight: 600
title: "6.6 - Use of sensors limited to the needs of the service"
description: "RGESN criterion 6.6: only trigger geolocation, the camera or the microphone at the user's request, offer an alternative without a sensor, stop the sensor as soon as it is no longer needed and disable unused sensors with the Permissions-Policy header."
icon: "sensors"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service solicit sensors on user devices only when needed, rather than permanently?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Frontend |
| **Criterion** | 6.6 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service operates without the use of sensors on user devices |
| **Occupations concerned** | Developer, UX/UI designer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce or limit the data exchanged, including personal data (such as webcam, microphone or geolocation, for instance), with the digital service.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Validation of alert, information and consent mechanisms before any device sensor is triggered by the user. Limit the activation of sensors to times when they are truly necessary for the proper functioning of the service or by activating a feature expressly requested by the user. The definition of "when they are truly needed" must be objectified for each use: the use of sensors must be minimal by default, but the user can also be offered a "degraded mode", to satisfy the desired essential purpose, optimising hardware resources and the battery in particular, without going as far as nominal or ideal operation.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify the display of alert and consent mechanisms before triggering any user-accepted device sensors. Periodically review that user device sensors’ duration of use is minimised.

The criterion is validated if an alert and consent mechanism is engaged by any triggering of the device's sensors.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Take stock of the sensors** and, for each one, the feature that justifies it, the precision needed and the alternative without a sensor: geolocation, camera, microphone, but also accelerometer, gyroscope or orientation.

**2. Only trigger the sensor on request, with an alternative.** Typing remains the main route, geolocation an aid, explained before the browser's window:

```html
<label for="town">Town or postcode</label>
<input id="town" name="town" autocomplete="postal-code">
<button type="button" id="locate-me">Use my location</button>
<p>Your location is only used to find the nearest places. It is not stored.</p>
```

```js
// showAround and suggestTyping: functions of the service
document.querySelector('#locate-me').addEventListener('click', () => {
  navigator.geolocation.getCurrentPosition(showAround, suggestTyping, {
    enableHighAccuracy: false,  // approximate location
    maximumAge: 10 * 60 * 1000, // reuses a location less than 10 minutes old
    timeout: 10000,
  });
});
```

According to [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/getCurrentPosition), `enableHighAccuracy: true` can lead to “increased power consumption (with a GPS chip on a mobile device for example)”; `false`, the default value, lets the device save its resources. This is the RGESN's “degraded mode”. For continuous tracking (`watchPosition`), call `clearWatch()` as soon as it is no longer needed.

**3. Stop the sensor as soon as it is no longer needed.** Removing the video from the page does not turn off the camera. Tested in Chromium 155: two seconds after the `<video>` element is removed, the track is still active (`live`); only `stop()` changes it to `ended`.

```js
let stream;

async function openCamera(video) {
  // Definition and frame rate limited to what is needed
  stream = await navigator.mediaDevices.getUserMedia({ video: { width: 640, height: 480, frameRate: 15 } });
  video.srcObject = stream;
}

function closeCamera(video) {
  stream?.getTracks().forEach((track) => track.stop());
  video.srcObject = null;
}
```

In the test, the camera was indeed opened at 640 × 480 at 15 frames per second. Also close the camera when the page is hidden (`visibilitychange` event, see [criterion 5.5](../../contenus/5-5_ecoute-seule/)).

**4. Disable unused sensors** with the `Permissions-Policy` header. For a service without sensors, with Nginx:

```nginx
add_header Permissions-Policy "accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=()" always;
```

A service that geolocates its users replaces `geolocation=()` with `geolocation=(self)`.

**5. Check.** When each page opens, no permission request should appear. The **Sensors** panel in Chrome's developer tools simulates a location or an orientation. To “periodically review” the duration of use, measure in the code the time between opening and stopping the sensor.

**6. Document** in the ecodesign declaration. For example: “Geolocation offered as an option, on click, with standard accuracy; search by town or postcode always available. Camera stopped as soon as the document has been read. Other sensors disabled by the Permissions-Policy header.” A service without sensors marks the criterion “Not applicable”.

{{% /tab %}}

{{% tab tabName="Browser permissions" id="Permissions du navigateur" %}}

Occupation(s) concerned: Developer

**The browser's permission is not enough.** Geolocation, camera and microphone only work after the user has agreed, in a browser window. This window does not say why the service needs the sensor, and if access is granted permanently, the browser no longer asks for it. Providing information and triggering the sensor at the right time therefore remain the responsibility of the service.

**The `Permissions-Policy` header disables what is not needed.** Tested on 30 October 2026 in Chromium 155, on a page that requests the location, with permission granted:

| Configuration | Result |
|---|---|
| Without the header | Location obtained |
| `Permissions-Policy: geolocation=()` | Immediate refusal, without a window: “Geolocation has been disabled in this document by permissions policy” |
| `Permissions-Policy: geolocation=(self)` | Location obtained |
| iframe from another origin, without an `allow` attribute | Immediate refusal |
| iframe from another origin, with `allow="geolocation"` | Location obtained |
| Same iframe, page with `geolocation=(self)` | Immediate refusal |

Iframes from other origins are therefore protected by default. The header mainly locks down third-party scripts loaded in the page itself, and documents the sensors that the service uses. According to [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy), an empty list `()` disables the feature “in top-level and nested browsing contexts”.

**The code of a sensor is not its use.** Searching for `geolocation` in a service's JavaScript is not enough: DiaLog's contains all of MapLibre's geolocation code, without ever calling it (see the case studies). The check is about actual calls.

{{% /tab %}}

{{% tab tabName="Native applications" id="Applications natives" %}}

Occupation(s) concerned: Developer

The same rules apply to an Android or iOS application. The CNUMR's [Best Practices Mobile](https://github.com/cnumr/best-practices-mobile) guidelines describe them as code smells: sensor left active when the application goes into the background (“Sensor Leak”), geolocation more precise or more frequent than necessary (“Thrifty Geolocation”), sensor events delivered one by one (“Sensor Coalesce”). With current APIs:

| Rule | Android | iOS |
|---|---|---|
| Stop the sensor as soon as it is no longer needed | `SensorManager.unregisterListener()` in `onPause()`, `removeLocationUpdates()` | `stopUpdatingLocation()`, `stopAccelerometerUpdates()` |
| Only the accuracy needed | `Priority.PRIORITY_BALANCED_POWER_ACCURACY` of the Google Play location provider; `ACCESS_COARSE_LOCATION` permission if an approximate location is enough | `desiredAccuracy = kCLLocationAccuracyHundredMeters` (accuracy of one hundred metres) |
| A one-off location rather than tracking | `getCurrentLocation()` | `requestLocation()` |
| Group or space out the measurements | `registerListener(…, maxReportLatencyUs)` | `accelerometerUpdateInterval`; leave `pausesLocationUpdatesAutomatically` set to `true`, its default value |

**These defects can be detected in the code.** The [creedengo](https://github.com/green-code-initiative/creedengo-rules-specifications/blob/main/RULES.md) SonarQube plugins flag, on Android and iOS, a sensor or location updates that are never stopped (rules GCI514 and GCI513) and geolocation accuracy that is too high (GCI524); on Android only, events that are not grouped (GCI500). The Android examples in the guidelines are partly dated: the `Camera` API they mention has been deprecated since Android 5.0, in favour of `camera2` ([documentation](https://developer.android.com/reference/android/hardware/Camera)).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, UX/UI designer

[Recommendation 7 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Limit the use of hardware components or sensors on user terminals”, adds an argument that the RGESN does not give: using sensors “can lead to premature wear and, in the event of failure, encourage replacement of the device”. It contains:
- [“Are the sensors being used as needed, rather than constantly?”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-technical-operations-carried-out-on-the-49de3d), with **Medium** priority, to be reviewed at each update;
- [“Are the pause functions available?”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-optimizing-the-uses-of-the-physical-components-298221);
- the advice [“Are predictive algorithms in place to avoid the use of physical sensors?”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-physical-sensors-provide-data-known-to-be-7a13ec), whose test helps to objectify the need: “What loss of accuracy is acceptable to the business teams?”;
- the advice [“Is the inaccessibility of a sensor […] treated to allow the service to be functional nonetheless”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-inaccessibility-of-physical-components-of-the-10ccbf): a service that works without a sensor remains usable on an old device or one whose sensor is broken.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) by Designers Éthiques mentions criterion 6.6: “Avoid using sensors on user devices.” Its three examples are all alternatives to be planned from the design stage:
- “geolocating the user is not necessarily required if a simple search by postcode is available”;
- “avoid using the webcam for two-factor authentication if SMS may be enough”;
- “favour writing over the use of the microphone”.

This is the RGESN's “degraded mode”: the essential use is still possible without a sensor, which also helps people who refuse access or do not have the sensor.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) do not mention sensors, but two success criteria apply to them:
- “API requests”, in the guideline [**“Use sustainable JavaScript and APIs”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis): “Only call client-side or server-side APIs when needed”;
- “Data ownership”, in the guideline [**“Promote responsible data practices”**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices): “Only collect and retain personal data for a defined purpose and for no longer than necessary”.

A location, an image or a sound are personal data: the goal of 6.6 ties in here with the GDPR and [criterion 1.6](../../strategie/1-6_collecte-donnees/).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The pages were recorded on 30 October 2026 in Chromium 155, emulating a smartphone. Calls to sensor APIs (geolocation, camera, microphone, orientation, motion) were monitored from loading, then during scrolling.

**Neither DiaLog, nor Musée d'arts de Nantes, nor SPOTE, nor the RGESN site use any sensor**, and none sends a `Permissions-Policy` header. The declarations say so in two ways:
- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) and [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) mark the criterion **“Not applicable”**: “No use of sensors on user devices” (DiaLog). The analysis confirms this for DiaLog, including on its map of restrictions. Yet its JavaScript contains `getCurrentPosition` and `watchPosition`: this is MapLibre's geolocation control, supplied with the library but absent from the map;
- [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validated”**: “The sensors on user devices are not used.” The RGESN provides for “Not applicable” in this case, and a criterion that is not applicable does not count in the score.

[Prix des carburants](https://www.prix-carburants.gouv.fr/) (the French government's fuel price site) shows lean use. The search is done “By town or postcode”; geolocation is an option, which the page does not trigger on opening. Its `Permissions-Policy` header only allows geolocation for the site itself (`geolocation=(self)`) and disables the other sensors: `accelerometer=()`, `camera=()`, `gyroscope=()`, `magnetometer=()`, `microphone=()`…

[cartes.gouv.fr](https://cartes.gouv.fr/explorer-les-cartes/) (the French government's map portal) and [France services](https://www.france-services.gouv.fr/) (local public service centres) also offer geolocation without triggering it on opening, but without a `Permissions-Policy` header.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- [criterion 1.6](../../strategie/1-6_collecte-donnees/) (data collection): a location, an image or a sound are personal data;
- [criterion 2.2](../../specifications/2-2_anciens-terminaux/) (older devices): a service that works without a sensor remains usable when the sensor is missing or no longer works;
- criteria [2.10](../../specifications/2-10_services-tiers/) and [4.4](../../ux-ui/4-4_activation-service-tiers/) (third-party services): a third-party script must not trigger a sensor, which the `Permissions-Policy` header prevents;
- [criterion 4.1](../../ux-ui/4-1_lecture-automatique/) (autoplay): like a video, a sensor does not start without an action by the user;
- [criterion 6.5](../6-5_chargement-ressources/) (useful resources): the code of a sensor that is never used is also a resource loaded for nothing.

{{% /tab %}}
{{< /tabs >}}
