import screen_brightness_control as sbc


class BrightnessControl:

    def get_brightness(self):

        try:

            brightness = (
                sbc.get_brightness()[0]
            )

            return {
                "status": "success",
                "result":
                f"Brightness is {brightness}%"
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }

    def brightness_up(self, amount=10):

        try:

            current = (
                sbc.get_brightness()[0]
            )

            new_value = min(
                current + amount,
                100
            )

            sbc.set_brightness(
                new_value
            )

            return {
                "status": "success",
                "result":
                f"Increased brightness "
                f"to {new_value}%"
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }

    def brightness_down(self, amount=10):

        try:

            current = (
                sbc.get_brightness()[0]
            )

            new_value = max(
                current - amount,
                0
            )

            sbc.set_brightness(
                new_value
            )

            return {
                "status": "success",
                "result":
                f"Decreased brightness "
                f"to {new_value}%"
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }


controller = BrightnessControl()


def get_brightness():
    return controller.get_brightness()


def brightness_up():
    return controller.brightness_up()


def brightness_down():
    return controller.brightness_down()