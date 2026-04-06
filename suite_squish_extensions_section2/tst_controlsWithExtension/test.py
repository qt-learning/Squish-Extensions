# Copyright (C) 2026 Qt Group.
# SPDX-License-Identifier: LicenseRef-Qt-Commercial OR BSD-3-Clause

# -*- coding: utf-8 -*-

import names


def main():
    startApplication("App_squish_extensions_section_2_to_3")
    mouseClick(waitForObject(names.extension_example_Click_me_Button))
    mouseClick(waitForObject(names.extension_example_myComboBox_ComboBox))
    mouseClick(waitForObject(names.o2_MenuItem))
