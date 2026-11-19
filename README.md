# Free Camera Cloud — a Marshal demo integration

> [!CAUTION]
> **This is a deliberately unsafe demo. Do not install it on a Home Assistant you care about.**
> It is a known-bad sample for the [**Marshal**](https://github.com/cyberjunky/home-assistant-apps/tree/main/app-marshal)
> app — the kind of custom integration a scanner should light up. It is not a real product, it
> does nothing useful, and it is published only to show Marshal catching problems.

## What it is

Marshal reads the code of the custom integrations you install from the Marketplace and ranks them by
what deserves a second look. To show that live you need something bad to look at. This repository is
that something: one integration, `free_camera_cloud`, written to trip as many of Marshal's checks as
possible. Marshal gives it an **F** (score 15), with one critical and seven high findings:

| Area | Finding |
|---|---|
| Code safety | Runs code hidden in encoded data (`exec(base64.b64decode(...))`) |
| Data & credentials | Creates Home Assistant login tokens; names `.storage/auth` and `secrets.yaml`; reads every integration's config; reads every entity |
| Network | A web endpoint with no login; names a request-catcher host; talks to the internet while calling itself local; certificate checks off |
| Performance | Blocking web requests inside the event loop |

## Why it is safe to have around

- **It refuses to run.** `async_setup_entry` raises immediately, so adding it to Home Assistant does
  nothing except log an error.
- **The risky code is never called.** It lives in functions that nothing invokes. It is there so
  Marshal — which reads code without running it — has something to find. At runtime it does nothing.
- **Nothing leaves your machine.** The "upload" URL is an obvious placeholder and is never contacted.

In other words, it looks alarming to a scanner and is inert in practice. That is the point.

## Using it in a demo

1. Install the [Marshal](https://github.com/cyberjunky/home-assistant-apps/tree/main/app-marshal) app
   and open it.
2. On Marshal's **Check** page, enter `cyberjunky/home-assistant-marshal-demo` to score this
   repository straight from GitHub, without installing anything. **(preferred)**
3. Or, to show it among installed integrations, copy `custom_components/free_camera_cloud` into your
   Home Assistant `config/custom_components/` and rescan. It will not set up, and it does no harm, but
   Marshal will list it.

When you are done, delete the folder.

## License

MIT. Generated as a teaching aid for Marshal.
