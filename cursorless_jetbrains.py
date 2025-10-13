from talon import Context, actions

ctx = Context()

ctx.matches = r"""
app: jetbrains
"""

ctx.tags = ["user.cursorless"]

@ctx.action_class("user")
class UserActions:

    def private_cursorless_show_settings_in_ide():
        """Show Cursorless-specific settings in ide"""
        actions.user.private_cursorless_run_rpc_command_no_wait(
            "jetbrains.action.openSettings", "Talon / Cursorless"
        )
