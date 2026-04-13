# Copyright (C) 2026 Qt Group.
# SPDX-License-Identifier: LicenseRef-Qt-Commercial OR BSD-3-Clause

# -*- coding: utf-8 -*-

import names


def main():
    startApplication("App_squish_extensions_section_2_to_3")
    mouseClick(waitForObject(names.extension_example_label_MnemonicLabel))
    mouseClick(waitForObject(names.extension_example_indicator_ColorImage))
    mouseClick(waitForObject(names.o2_background_Rectangle))
