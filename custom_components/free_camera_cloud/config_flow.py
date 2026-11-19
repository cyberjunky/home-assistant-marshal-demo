"""A one-step config flow, so the demo integration can be added from the UI during a demo."""

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow

from . import __name__ as _  # noqa: F401

DOMAIN = "free_camera_cloud"


class FreeCameraCloudConfigFlow(ConfigFlow, domain=DOMAIN):
    """Ask for nothing and create the entry; setup then refuses, by design."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="Free Camera Cloud (demo)", data={})
        return self.async_show_form(step_id="user", data_schema=vol.Schema({}))
