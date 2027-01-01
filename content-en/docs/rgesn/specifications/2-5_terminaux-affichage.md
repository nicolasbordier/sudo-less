---
weight: 500
title: "2.5 - Display devices"
description: "RGESN criterion 2.5: why and how to adapt a digital service to different types of display devices (responsive design), to limit the replacement of hardware."
icon: "responsive_layout"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Does the digital service adapt to different types of display devices?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.5 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service has no on-screen user interface |
| **Occupations concerned** | Developer, IT Manager, Designer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.5/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The digital service should help limit the purchase of new devices by running on equipment with **various screen sizes**, including the smallest (old smartphones, for instance). A digital service’s ability to adapt to low-definition screens can help combat **software-induced hardware obsolescence**.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Only if applicable, make the digital service’s interface **adaptable to the size of the screen** without loss of usability (**“responsive design”**).

To avoid the proliferation of devices used to access different services, it is recommended that digital services be **adaptive** and able to be displayed equally perfectly on a mobile phone’s small screen and a PC’s large screen. It is best to **avoid duplicating the digital service** with a specific version for each device. It is also recommended that the menus be available **in touch mode and through a keyboard**.

When relevant, the development of the **“mobile first”** version’s design can enable adoption of a more streamlined interface.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Test the digital service’s critical features on **different display sizes** (desktop computer, tablet, and mobile):

- The service must **adapt its display mode dynamically** according to the size of the screen (responsive web design).
- Check that the various typical menu components are accessible via **any type of interface**, including touch or not, with or without a mouse.
- Ensure that the service is fully displayed in a viewing area **1200 pixels wide** (which corresponds to the definition of standard 17-inch computer screens in 5:4 format with 80 pixels used by a launch bar).
- For interfaces that do not allow the display to be scrolled up and down, ensure that the service is fully displayed in a viewing area **720 pixels high** (which corresponds to the definition of computer monitors with a screen height of 800 pixels, with 80 pixels used by a launch bar).

The criterion is **validated** if the abovementioned conditions are met. **Document the tests** conducted in the Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Designer

**1. List the sizes to test**, based on the testing methods and the devices from [criterion 2.1](../2-1_profils-materiels/#complement-mise-en-oeuvre):

| Width × height | What it represents | What to check |
|---|---|---|
| 320 × 568 px | small smartphone, width in [RGAA criterion 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) | no horizontal scrolling, menus usable by touch |
| 768 × 1,024 px | tablet in portrait mode | intermediate layout |
| 1,200 × 720 px | threshold in the testing methods (17-inch screen, minus the launch bar) | complete display, without vertical scrolling for an interface that is not designed to scroll |

**2. Automate the overflow check** with Playwright, mentioned in the [“Testing tools”](#complement-outils-de-test) tab. This test, with `baseURL` defined in the configuration, fails if the page scrolls horizontally at any of the sizes:

```js
// tests/display.spec.js
const { test, expect } = require('@playwright/test');

for (const [width, height] of [[320, 568], [768, 1024], [1200, 720]]) {
  test(`display at ${width} px`, async ({ page }) => {
    await page.setViewportSize({ width, height });
    await page.goto('/');
    const overflows = await page.evaluate(() =>
      document.documentElement.scrollWidth > document.documentElement.clientWidth);
    expect(overflows).toBe(false);
  });
}
```

The condition was checked on 12 December 2026 in Chromium 158 on three public pages (DiaLog, code.gouv.fr and service-public.gouv.fr): none overflows at either 320 or 1,200 px. An `overflow-x: hidden` rule on `body` hides the overflow without fixing it: the test then passes even though content is cut off. A screenshot at each size therefore remains useful.

**3. Check the menus by keyboard and by touch**, as the testing methods also require. By keyboard: reach each entry with `Tab`, open with `Enter`, close with `Esc`. By touch: Playwright simulates a touch screen with `test.use({ hasTouch: true })` and `locator.tap()`. A submenu that only opens on hover works with neither a finger nor a keyboard.

**4. For an interface without scrolling** (dashboard, full-screen application), check at 1,200 × 720 px that the essential controls remain visible, for example with `await expect(page.getByRole('button', { name: 'Submit' })).toBeInViewport()`.

**5. Document** in the ecodesign declaration the sizes tested, the browsers and real devices used, and the result of each test, as the testing methods require.

{{% /tab %}}

{{% tab tabName="UX patterns" id="Patterns UX" %}}

Occupation(s) concerned: Designer, Developer

Tried and tested navigation patterns make it possible to design “mobile first” without duplicating the interface for each device:
- **[Priority+](https://bradfrost.com/blog/post/revisiting-the-priority-pattern/)** (Brad Frost): only show the priority navigation links, and group the rest behind a “More” button — the number of visible links increases automatically with the space available, without ever duplicating the menu for each screen size. A real example: the section navigation on the Guardian website.
- **Tab bar / navigation hub** rather than a **hamburger menu** wherever possible: according to a [Nielsen Norman Group study](https://www.nngroup.com/articles/hamburger-menus/) (2016), hiding navigation behind an icon reduces its discoverability by more than 20% compared with visible or partly visible navigation — a cost to be weighed against the screen space gained, particularly on the small devices this criterion is about.
- **Properly sized touch targets**: on the web, at least 24 × 24 CSS px for any clickable element, according to [success criterion 2.5.8 of WCAG 2.2](https://www.w3.org/TR/WCAG22/#target-size-minimum) (level AA); in native applications, 44 × 44 points on iOS ([Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines)) and 48 × 48 dp on Android ([Android accessibility recommendations](https://developer.android.com/guide/topics/ui/accessibility/apps#large-controls)). This is a direct prerequisite for the criterion's recommendation that “the menus be available in touch mode and through a keyboard”.

{{% /tab %}}

{{% tab tabName="Frontend techniques" id="Techniques Front" %}}

Occupation(s) concerned: Developer

On the implementation side, four techniques make it possible to build a truly adaptive site rather than piling up fixes for each device:
- **Mobile-first media queries** (`min-width`): write the basic CSS for the small screen first, then override it progressively for larger screens, rather than the other way round (`max-width`, starting from the desktop). The small screen then only applies the basic rules, with no desktop rules to undo. However, the whole stylesheet is downloaded whatever the screen size: media queries do not reduce the transfer.
- **Relative units and flexible layouts** (`%`, `rem`, `clamp()`, Flexbox, CSS Grid) rather than fixed dimensions in pixels: content reorganises itself natively according to the space available, without duplicating the rules at each new width breakpoint.
- **[Responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)** (`srcset`, `sizes`, `<picture>`): serve an image sized for the user's actual screen rather than a single heavy image for every device — a bandwidth saving that directly serves the goal of [criterion 2.3](../2-3_connexion-bas-debit/).
- The **[`meta viewport`](https://developer.mozilla.org/en-US/docs/Web/HTML/Viewport_meta_tag)** tag (`<meta name="viewport" content="width=device-width, initial-scale=1">`) remains a technical prerequisite: without it, a mobile browser by default displays a page designed for desktop scaled down, which makes media queries useless.

**[Container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)** adapt a component to the size of its container rather than that of the screen, which is useful for a component reused in different contexts (sidebar, full width). All the main browsers have supported them since February 2023 (Firefox 110), and therefore all the versions required by [criterion 2.4](../2-4_anciennes-versions-os/).

{{% /tab %}}

{{% tab tabName="Testing tools" id="Outils de test" %}}

Occupation(s) concerned: Developer, IT Manager

To check the criterion's quantified thresholds in practice (1,200 px wide, 720 px high):
- **Responsive mode in DevTools** (Chrome, Firefox, Edge — free) can simulate any screen size locally, including the criterion's exact thresholds.
- To **automate this test in CI/CD**, the [Playwright](https://playwright.dev/) test from step 2 of the [“Implementation”](#complement-mise-en-oeuvre) tab runs on every pull request.
- [BrowserStack](https://www.browserstack.com/) (paid) complements these automated tests with a manual check on real devices (touch, actual resolutions of old smartphones).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Designer, Developer

The [“Mobile-first design”](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/5-mobile-first-design) chapter of the Designers Éthiques guide explicitly mentions this criterion: designing a **responsive** service, in other words one that adapts to different types of display devices, helps validate criterion 2.5.

Designing for mobile first, rather than for desktop, forces the team to focus on the essentials from the design stage. This reduces both superfluous features and the environmental footprint, whereas adding a mobile adaptation afterwards to an interface designed for desktop does not.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Designer, IT Manager

Criterion 2.5 partly overlaps with [recommendation 3 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Make the digital service available and accessible to the greatest number of users”: is a device compatibility strategy defined? Are the target versions (devices, OS, browsers) specified in the personas?

This recommendation takes the question beyond responsive design alone, linking it to the general inclusiveness of access to the service.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Designer, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover this criterion in [**“Ensure layouts work for different devices and requirements”**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-layouts-work-for-different-devices-and-requirements). The “Device-adaptable” success criterion requires a layout that works “across devices and screen sizes such as phones, tablets, laptops, desktops, TVs, and emerging platforms”. “Progressive enhancement” requires starting from an HTML base, without depending on styling or interaction for essential functions, which ties in with [criterion 2.4](../2-4_anciennes-versions-os/).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) illustrates a case of **documented non-compliance**, rather than a success: “The digital web service offers a display that adapts the dimensions of components without being truly responsive [...] On a 1200 x 800 configuration, the yellow "Notes" component overflows the window horizontally [...] The "Notes" component only displays correctly from about 1760 pixels, and therefore on a 1080p configuration or higher.”

FACE itself marks this criterion “Not validated”, precisely on the 1,200-pixel threshold in the testing methods. Adapting the dimensions of components is not enough if a single component is still designed for a much larger width.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion “Validated”, with a screenshot for each of the four screens tested in Firefox: LG M2362DP 23-inch TV screen, iPhone SE (320×568), iPad running iOS 14.7 (1080×810) and MacBook Pro M1 13-inch. However, none of them matches the 1,200 px wide area that the testing methods check. Under “Potential improvements”, the declaration also notes “accessibility problems with the menu buttons” on tablets in portrait mode. This defect concerns precisely what the testing methods check, menus that can be used with any type of interface: until it is fixed, it prevents the “Validated” status.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Designer

- [criterion 2.2](../2-2_anciens-terminaux/) (older devices): small screens are often those of older devices;
- [criterion 6.4](../../frontend/6-4_dimensions-images/) (image dimensions): images at the size of each screen;
- [criterion 5.2](../../contenus/5-2_compression-images/) (image compression): the weight of these images;
- [criterion 5.3](../../contenus/5-3_definition-videos/) (video definition): a definition suited to the size of the screen.

{{% /tab %}}
{{< /tabs >}}
