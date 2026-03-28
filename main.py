from QTS3native import qtElements
from QTS3native.qtElements import bind_vals
from QTS3native.rpcs3Hooks import Controller, ControllerThread 
from PyQt5.QtWidgets import QApplication
import sys
import struct


class main_menu(qtElements.sub_menu):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.set_title("Trickline Cheats")

        self.remove_varials_button = qtElements.menu_item()
        self.remove_varials_button.set_text("Remove Varials")
        
        self.ollie_height_slider = qtElements.menu_slider_item()
        self.ollie_height_slider.set_range((1, 100))
        self.ollie_height_slider.set_label("Ollie Height (LS)")

        self.ollie_height_toggle = qtElements.menu_option_item()
        self.ollie_height_toggle.set_label("Ollie Height Enabled")
        self.ollie_height_toggle.add_items([
            qtElements.menu_option("Enabled"),
            qtElements.menu_option("Disabled")
        ])

        self.last_left_stick = False
        self.ollie_height_on = False

        self.internal_menu = None

        self.add_item(self.remove_varials_button)
        self.add_item(self.ollie_height_slider)
        self.add_item(self.ollie_height_toggle)

        self.set_selected_item(self.remove_varials_button)

        self.events()

    def b_button_pressed(self):
        super().b_button_pressed()

        if self.menu_controller:
            self.menu_controller.close_menu()
    

    def events(self):
        self.remove_varials_button.clicked.connect(self.remove_varials)

    def _set_menu_controller(self, menu_controller):
        super()._set_menu_controller(menu_controller)
        self.menu_controller.controller.state_changed.connect(self.controller_change)

        self.internal_menu = self.menu_controller.internal_menu_controller

    def remove_varials(self):
        aobs = {
            "varial kickflip": bytes.fromhex(
                "3D 60 A9 17 36 C1 55 E7 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 60 A9 17 36 C1 55 E7 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 60 A9 17 36 C1 55 E7 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 60 A9 17 36 C1 55 E7 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00"
            ),

            "varial heelflip": bytes.fromhex(
                "3D 60 A9 17 36 BE BC 9C 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00"
                "3D 60 A9 17 36 BE BC 9C 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00"
                "3D 60 A9 17 36 BE BC 9C 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00"
                "3D 60 A9 17 36 BE BC 9C 4E 5C FE 19 00 00 00 00 00 00 00 00 00 00 00 00"
            ),

            "nollie varial heelflip": bytes.fromhex(
                "3D 5A 89 8F 86 A3 23 4B 49 A1 59 84 B0 1C 31 90 00 00 00 00 00 00 00 00 "
                "3D 5A 89 8F 86 A3 23 4B 49 A1 59 84 B0 1C 31 90 00 00 00 00 00 00 00 00 "
                "3D 5A 89 8F 86 A3 23 4B 49 A1 59 84 B0 1C 31 90 00 00 00 00 00 00 00 00 "
                "3D 5A 89 8F 86 A3 23 4B 49 A1 59 84 B0 1C 31 90 00 00 00 00 00 00 00 00"
            ),

            "nollie varial kickflip": bytes.fromhex(
                "3D 5A 89 8F 86 A3 23 C1 40 0F 77 B4 B0 1C 31 90 00 00 00 00 00 00 00 00 "
                "3D 5A 89 8F 86 A3 23 C1 40 0F 77 B4 B0 1C 31 90 00 00 00 00 00 00 00 00 "
                "3D 5A 89 8F 86 A3 23 C1 40 0F 77 B4 B0 1C 31 90 00 00 00 00 00 00 00 00 "
                "3D 5A 89 8F 86 A3 23 C1 40 0F 77 B4 B0 1C 31 90 00 00 00 00 00 00 00 00"
            ),

            "360 flip": bytes.fromhex(
                "3D 49 1C E2 6A 59 D3 B6 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 49 1C E2 6A 59 D3 B6 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 49 1C E2 6A 59 D3 B6 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 49 1C E2 6A 59 D3 B6 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00"
            ),

            "laser flip": bytes.fromhex(
                "3D 58 49 C9 86 4C D6 3D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 58 49 C9 86 4C D6 3D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 58 49 C9 86 4C D6 3D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 58 49 C9 86 4C D6 3D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00"
            ),

            "nollie 360 flip": bytes.fromhex(
                "3D 5A 85 63 06 C8 F4 1D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 5A 85 63 06 C8 F4 1D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 5A 85 63 06 C8 F4 1D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 5A 85 63 06 C8 F4 1D 33 F3 5C 20 00 00 00 00 00 00 00 00 00 00 00 00"
            ),

            "nollie laser flip": bytes.fromhex(
                "3D 5A 88 13 8A EB 02 07 7F 6D 46 D8 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 5A 88 13 8A EB 02 07 7F 6D 46 D8 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 5A 88 13 8A EB 02 07 7F 6D 46 D8 00 00 00 00 00 00 00 00 00 00 00 00 "
                "3D 5A 88 13 8A EB 02 07 7F 6D 46 D8 00 00 00 00 00 00 00 00 00 00 00 00"
            ),
        }

        scan_range = (0x300000000, 0x350000000)

        rpcs3_process = self.menu_controller.internal_menu_controller.rpcs3_process

        varial_kickflip_addresses:tuple        = self.internal_menu.aob_scan_between_regions_all(scan_range[0],scan_range[1],(aobs["varial kickflip"]))
        varial_heelflip_addresses:tuple        = self.internal_menu.aob_scan_between_regions_all(scan_range[0],scan_range[1],(aobs["varial heelflip"]))
        nollie_varial_heelflip_addresses:tuple = self.internal_menu.aob_scan_between_regions_all(scan_range[0],scan_range[1],(aobs["nollie varial heelflip"]))
        nollie_varial_kickflip_addresses:tuple = self.internal_menu.aob_scan_between_regions_all(scan_range[0],scan_range[1],(aobs["nollie varial kickflip"]))


        for address in varial_kickflip_addresses:
            rpcs3_process.write_bytes(address, aobs["360 flip"], 96)

        for address in varial_heelflip_addresses:
            rpcs3_process.write_bytes(address, aobs["laser flip"], 96)
        
        for address in nollie_varial_heelflip_addresses:
            rpcs3_process.write_bytes(address, aobs["nollie laser flip"], 96)

        for address in nollie_varial_kickflip_addresses:
            rpcs3_process.write_bytes(address, aobs["nollie 360 flip"], 96)

    def controller_change(self,controller:Controller):


        enabled = (self.ollie_height_toggle.current_option().value() == "Enabled")

        ollie_height = self.ollie_height_slider.value()


        if controller.left_stick.click == True:
            if self.last_left_stick != controller.left_stick.click:
                if enabled == True:
                    rpcs3_process = self.menu_controller.internal_menu_controller.rpcs3_process

                    if self.ollie_height_on == False:
                        ollie_value = -1 - ollie_height
                        rpcs3_process.write_bytes(0x301857F1C,struct.pack(">f",ollie_value),4)
                        self.ollie_height_on = True
                    elif self.ollie_height_on == True:
                        rpcs3_process.write_bytes(0x301857F1C,struct.pack(">f",-2),4)
                        self.ollie_height_on = False

        self.last_left_stick = controller.left_stick.click

if __name__ == "__main__":

    Qapp = QApplication(sys.argv)

    menu = main_menu()

    menu_controller = qtElements.menu_controller()
    menu_controller.set_menu(menu)

    binds = bind_vals()

    menu_controller.set_bind([binds.left_trigger, binds.right_stick_click])
    

    sys.exit(Qapp.exec_())