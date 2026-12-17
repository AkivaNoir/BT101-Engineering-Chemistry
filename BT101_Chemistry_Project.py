
# ============================================================
# BT101 - ENGINEERING CHEMISTRY
# Complete Project: All 8 Assignments
# Language: Python
# ============================================================

# ---------------- ASSIGNMENT 1 ----------------
# Water Analysis and Hardness Calculation

def assignment_1():
    print("\n--- ASSIGNMENT 1: WATER ANALYSIS ---")

    sample = float(input("Enter water sample volume (mL): "))
    edta = float(input("Enter EDTA consumed (mL): "))
    molarity = float(input("Enter EDTA molarity (mol/L): "))

    if sample <= 0 or edta < 0 or molarity <= 0:
        print("Invalid input!")
        return

    hardness = (edta * molarity * 100000) / sample

    print("\nTotal Hardness:", round(hardness, 2), "mg/L as CaCO3")

    if hardness <= 60:
        print("Category: Soft Water")
    elif hardness <= 120:
        print("Category: Moderately Hard Water")
    elif hardness <= 180:
        print("Category: Hard Water")
    else:
        print("Category: Very Hard Water")

    temporary = float(input("Enter temporary hardness (mg/L): "))

    if temporary < 0 or temporary > hardness:
        print("Invalid temporary hardness!")
        return

    permanent = hardness - temporary

    print("Temporary Hardness:", round(temporary, 2), "mg/L")
    print("Permanent Hardness:", round(permanent, 2), "mg/L")

    if hardness > 0:
        print("Temporary Hardness Percentage:",
              round(temporary / hardness * 100, 2), "%")
        print("Permanent Hardness Percentage:",
              round(permanent / hardness * 100, 2), "%")


# ---------------- ASSIGNMENT 2 ----------------
# Boiler Water Treatment and Softening

def assignment_2():
    print("\n--- ASSIGNMENT 2: BOILER WATER TREATMENT ---")

    volume = float(input("Enter water volume to be treated (litres): "))

    if volume <= 0:
        print("Volume must be positive.")
        return

    print("\nEnter salt concentrations in mg/L.")
    ca_hco3 = float(input("Calcium bicarbonate Ca(HCO3)2: "))
    mg_hco3 = float(input("Magnesium bicarbonate Mg(HCO3)2: "))
    ca_cl = float(input("Calcium chloride CaCl2: "))
    mg_cl = float(input("Magnesium chloride MgCl2: "))
    ca_so4 = float(input("Calcium sulphate CaSO4: "))
    mg_so4 = float(input("Magnesium sulphate MgSO4: "))

    salts = [ca_hco3, mg_hco3, ca_cl, mg_cl, ca_so4, mg_so4]

    if any(x < 0 for x in salts):
        print("Concentrations cannot be negative.")
        return

    # Convert salt concentrations into CaCO3 equivalents
    ca_temporary = ca_hco3 * 100.09 / 162.11
    mg_temporary = mg_hco3 * 100.09 / 146.34

    ca_permanent = (
        ca_cl * 100.09 / 110.98
        + ca_so4 * 100.09 / 136.14
    )

    mg_permanent = (
        mg_cl * 100.09 / 95.21
        + mg_so4 * 100.09 / 120.37
    )

    # Theoretical chemical requirements
    lime = (74.09 / 100.09) * (
        ca_temporary + 2 * mg_temporary + mg_permanent
    )

    soda = (105.99 / 100.09) * (
        ca_permanent + mg_permanent
    )

    # Convert mg/L into total kg for the given water volume
    lime_kg = lime * volume / 1000000
    soda_kg = soda * volume / 1000000

    print("\nCHEMICAL REQUIREMENTS")
    print("Lime required:", round(lime, 2), "mg/L")
    print("Soda required:", round(soda, 2), "mg/L")
    print("Total chemicals:", round(lime + soda, 2), "mg/L")

    print("\nFor", volume, "litres of water:")
    print("Total lime:", round(lime_kg, 4), "kg")
    print("Total soda:", round(soda_kg, 4), "kg")

    print("\nMETHODS OF WATER SOFTENING")

    print("\n1. Lime-Soda Process")
    print("Uses lime and soda to remove calcium and magnesium ions.")

    print("\n2. Zeolite Process")
    print("Uses sodium zeolite to exchange sodium ions with hardness ions.")

    print("\n3. Ion-Exchange Process")
    print("Uses ion-exchange resins to remove dissolved ions.")


# ---------------- ASSIGNMENT 3 ----------------
# Lubricants and Viscosity Index

def calculate_vi(v40, v100, L, H):
    if v40 <= 0 or v100 <= 0 or L <= H:
        return None

    if v40 <= H:
        import math
        N = (math.log10(H) - math.log10(v40)) / math.log10(v100)
        VI = ((10 ** N - 1) / 0.00715) + 100
    else:
        VI = ((L - v40) / (L - H)) * 100

    return VI


def assignment_3():
    print("\n--- ASSIGNMENT 3: LUBRICANTS ---")

    lubricants = []

    for i in range(2):
        print("\nEnter details of Lubricant", i + 1)

        v40 = float(input("Kinematic viscosity at 40 C (cSt): "))
        v100 = float(input("Kinematic viscosity at 100 C (cSt): "))

        if v40 <= 0 or v100 <= 0:
            print("Viscosity must be positive.")
            return

        L = float(input("Enter ASTM reference value L: "))
        H = float(input("Enter ASTM reference value H: "))

        VI = calculate_vi(v40, v100, L, H)

        flash = float(input("Enter flash point (C): "))
        fire = float(input("Enter fire point (C): "))
        cloud = float(input("Enter cloud point (C): "))
        pour = float(input("Enter pour point (C): "))

        lubricants.append({
            "v40": v40,
            "v100": v100,
            "VI": VI,
            "flash": flash,
            "fire": fire,
            "cloud": cloud,
            "pour": pour
        })

        print("\nViscosity ratio (v40/v100):",
              round(v40 / v100, 3))

        if VI is not None:
            print("Viscosity Index:", round(VI, 2))
        else:
            print("Could not calculate VI. Check L, H and viscosity values.")

        print("Flash Point:", flash, "C")
        print("Fire Point:", fire, "C")
        print("Cloud Point:", cloud, "C")
        print("Pour Point:", pour, "C")

        print("\nFlash point is the temperature at which vapours ignite briefly.")
        print("Fire point is the temperature at which vapours continue burning.")
        print("Cloud point is the temperature at which wax first appears.")
        print("Pour point is the lowest temperature at which oil flows.")

    print("\nCOMPARISON OF LUBRICANTS")

    vi1 = lubricants[0]["VI"]
    vi2 = lubricants[1]["VI"]

    if vi1 is not None and vi2 is not None:
        if vi1 > vi2:
            print("Lubricant 1 has a higher Viscosity Index.")
        elif vi2 > vi1:
            print("Lubricant 2 has a higher Viscosity Index.")
        else:
            print("Both lubricants have equal Viscosity Index.")

    print("A higher VI generally means viscosity changes less with temperature.")


# ---------------- ASSIGNMENT 4 ----------------
# Polymer Classification

def assignment_4():
    print("\n--- ASSIGNMENT 4: POLYMER CLASSIFICATION ---")

    polymers = {
        "pvc": {
            "name": "PVC",
            "type": "Thermoplastic",
            "monomer": "Vinyl chloride",
            "properties": "Durable, chemical resistant and insulating",
            "uses": "Pipes, cables and flooring"
        },
        "pmma": {
            "name": "PMMA",
            "type": "Thermoplastic",
            "monomer": "Methyl methacrylate",
            "properties": "Transparent, lightweight and weather resistant",
            "uses": "Lenses, signboards and windows"
        },
        "teflon": {
            "name": "Teflon (PTFE)",
            "type": "Thermoplastic",
            "monomer": "Tetrafluoroethylene",
            "properties": "Non-stick, heat and chemical resistant",
            "uses": "Non-stick coatings and electrical insulation"
        },
        "nylon-6": {
            "name": "Nylon-6",
            "type": "Thermoplastic",
            "monomer": "Caprolactam",
            "properties": "Strong, tough and abrasion resistant",
            "uses": "Textiles, ropes and machine parts"
        },
        "nylon-6,6": {
            "name": "Nylon-6,6",
            "type": "Thermoplastic",
            "monomer": "Hexamethylenediamine and adipic acid",
            "properties": "Strong, tough and heat resistant",
            "uses": "Tyre cords, fabrics and gears"
        },
        "polyester": {
            "name": "Polyester (PET)",
            "type": "Thermoplastic",
            "monomer": "Ethylene glycol and terephthalic acid",
            "properties": "Strong, lightweight and wrinkle resistant",
            "uses": "Clothing, bottles and packaging"
        },
        "phenol-formaldehyde": {
            "name": "Phenol-Formaldehyde (Bakelite)",
            "type": "Thermosetting",
            "monomer": "Phenol and formaldehyde",
            "properties": "Hard, heat resistant and electrical insulating",
            "uses": "Switches, handles and electrical fittings"
        },
        "urea-formaldehyde": {
            "name": "Urea-Formaldehyde",
            "type": "Thermosetting",
            "monomer": "Urea and formaldehyde",
            "properties": "Hard, rigid and good electrical insulator",
            "uses": "Adhesives, laminates and electrical fittings"
        },
        "buna-n": {
            "name": "Buna-N",
            "type": "Elastomer (Synthetic rubber)",
            "monomer": "1,3-Butadiene and acrylonitrile",
            "properties": "Oil and fuel resistant",
            "uses": "Seals, hoses and gaskets"
        },
        "buna-s": {
            "name": "Buna-S",
            "type": "Elastomer (Synthetic rubber)",
            "monomer": "1,3-Butadiene and styrene",
            "properties": "Good abrasion resistance",
            "uses": "Tyres and footwear"
        },
        "pla": {
            "name": "PLA",
            "type": "Biodegradable thermoplastic",
            "monomer": "Lactic acid",
            "properties": "Biodegradable under suitable conditions",
            "uses": "Compostable packaging and 3D printing"
        },
        "pha": {
            "name": "PHA",
            "type": "Biodegradable polyester",
            "monomer": "Produced by microorganisms",
            "properties": "Biodegradable and biocompatible",
            "uses": "Packaging and medical applications"
        }
    }

    print("Available polymers:")
    print(", ".join(polymers.keys()))

    choice = input("\nEnter polymer name: ").lower().strip()
    choice = choice.replace(" ", "-")

    if choice == "nylon-66":
        choice = "nylon-6,6"

    if choice in polymers:
        p = polymers[choice]
        print("\nPolymer:", p["name"])
        print("Classification:", p["type"])
        print("Monomer(s):", p["monomer"])
        print("Properties:", p["properties"])
        print("Uses:", p["uses"])
    else:
        print("Polymer not found in the database.")


# ---------------- ASSIGNMENT 5 ----------------
# Electronic Configuration and Periodic Properties

def assignment_5():
    print("\n--- ASSIGNMENT 5: ELECTRONIC CONFIGURATION ---")

    atomic_number = int(input("Enter atomic number (1-118): "))

    if atomic_number < 1 or atomic_number > 118:
        print("Enter an atomic number between 1 and 118.")
        return

    elements = [
        "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
        "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar",
        "K", "Ca"
    ]

    names = [
        "Hydrogen", "Helium", "Lithium", "Beryllium", "Boron",
        "Carbon", "Nitrogen", "Oxygen", "Fluorine", "Neon",
        "Sodium", "Magnesium", "Aluminium", "Silicon",
        "Phosphorus", "Sulphur", "Chlorine", "Argon",
        "Potassium", "Calcium"
    ]

    # Aufbau orbital filling order
    orbitals = [
        (1, "s", 2), (2, "s", 2), (2, "p", 6),
        (3, "s", 2), (3, "p", 6), (4, "s", 2),
        (3, "d", 10), (4, "p", 6), (5, "s", 2),
        (4, "d", 10), (5, "p", 6), (6, "s", 2),
        (4, "f", 14), (5, "d", 10), (6, "p", 6),
        (7, "s", 2), (5, "f", 14), (6, "d", 10),
        (7, "p", 6)
    ]

    remaining = atomic_number
    config = []

    for n, subshell, capacity in orbitals:
        if remaining <= 0:
            break

        electrons = min(remaining, capacity)
        config.append((n, subshell, electrons))
        remaining -= electrons

    # Common electronic configuration exceptions
    exceptions = {
        24: [(1, "s", 2), (2, "s", 2), (2, "p", 6),
             (3, "s", 2), (3, "p", 6), (4, "s", 1), (3, "d", 5)],
        29: [(1, "s", 2), (2, "s", 2), (2, "p", 6),
             (3, "s", 2), (3, "p", 6), (4, "s", 1), (3, "d", 10)],
        41: [(1, "s", 2), (2, "s", 2), (2, "p", 6),
             (3, "s", 2), (3, "p", 6), (4, "s", 2),
             (3, "d", 10), (4, "p", 6), (5, "s", 1), (4, "d", 4)],
        42: [(1, "s", 2), (2, "s", 2), (2, "p", 6),
             (3, "s", 2), (3, "p", 6), (4, "s", 1),
             (3, "d", 10), (4, "p", 6), (5, "s", 1), (4, "d", 5)],
        46: [(1, "s", 2), (2, "s", 2), (2, "p", 6),
             (3, "s", 2), (3, "p", 6), (4, "s", 2),
             (3, "d", 10), (4, "p", 6), (5, "s", 0), (4, "d", 10)],
        47: [(1, "s", 2), (2, "s", 2), (2, "p", 6),
             (3, "s", 2), (3, "p", 6), (4, "s", 2),
             (3, "d", 10), (4, "p", 6), (5, "s", 1), (4, "d", 10)]
    }

    if atomic_number in exceptions:
        config = exceptions[atomic_number]

    config = [x for x in config if x[2] > 0]

    print("\nElement:", names[atomic_number - 1]
          if atomic_number <= 20 else "Element " + str(atomic_number))
    print("Atomic Number:", atomic_number)

    configuration = " ".join(
        str(n) + subshell + str(electrons)
        for n, subshell, electrons in config
    )

    print("Electronic Configuration:", configuration)

    period = max(x[0] for x in config)
    last_subshell = config[-1][1]

    print("Period:", period)

    block = last_subshell.upper() + "-block"
    print("Block:", block)

    if last_subshell == "f":
        print("Classification: Inner Transition Element")
    elif last_subshell == "d":
        print("Classification: Transition Element")
    else:
        print("Classification: Representative Element")

    # Valence electrons: outermost shell electrons
    valence = sum(e for n, s, e in config if n == period)
    print("Outermost shell electrons:", valence)

    if atomic_number <= 20:
        print("\nFirst 20 elements database:")
        for i in range(20):
            print(i + 1, "-", elements[i], "-", names[i])


# ---------------- ASSIGNMENT 6 ----------------
# Wavelength to Frequency and Wavenumber

def assignment_6():
    print("\n--- ASSIGNMENT 6: WAVELENGTH CONVERSION ---")

    wavelength = float(input("Enter wavelength in micrometres (um): "))

    if wavelength <= 0:
        print("Wavelength must be positive.")
        return

    c = 3 * 10**8

    # Convert micrometres into metres
    wavelength_m = wavelength * 10**-6

    # Convert micrometres into centimetres
    wavelength_cm = wavelength * 10**-4

    frequency = c / wavelength_m
    wavenumber = 1 / wavelength_cm

    print("\nFrequency:", "{:.4e}".format(frequency), "Hz")
    print("Wavenumber:", round(wavenumber, 2), "cm^-1")


# ---------------- ASSIGNMENT 7 ----------------
# Beer-Lambert Law

def assignment_7():
    print("\n--- ASSIGNMENT 7: BEER-LAMBERT LAW ---")

    absorbance = float(input("Enter absorbance (A): "))
    epsilon = float(input("Enter molar absorptivity (L mol^-1 cm^-1): "))
    path = float(input("Enter path length (cm): "))

    if absorbance < 0 or epsilon <= 0 or path <= 0:
        print("Invalid input!")
        return

    # Beer-Lambert Law: A = epsilon * c * l
    concentration = absorbance / (epsilon * path)

    print("\nConcentration:", "{:.6e}".format(concentration), "mol/L")
    print("Beer-Lambert Law: A = epsilon x c x l")


# ---------------- ASSIGNMENT 8 ----------------
# IR Functional Group Identification

def assignment_8():
    print("\n--- ASSIGNMENT 8: IR FUNCTIONAL GROUP IDENTIFICATION ---")

    peak = float(input("Enter IR peak wavenumber (cm^-1): "))

    if peak <= 0:
        print("Peak value must be positive.")
        return

    print("\nPROBABLE FUNCTIONAL GROUP")

    if 1650 <= peak <= 1750:
        print("C=O: Carbonyl group")
    elif 3200 <= peak <= 3600:
        print("O-H: Hydroxyl group")
    elif 2850 <= peak <= 3000:
        print("C-H: Alkane group")
    elif 2100 <= peak <= 2260:
        print("C≡N or C≡C: Triple bond region")
    elif 1000 <= peak <= 1300:
        print("C-O: Ether or alcohol region")
    elif 1500 <= peak <= 1600:
        print("C=C: Alkene or aromatic ring region")
    else:
        print("No common functional group identified in this simple database.")

    print("\nNote: IR peak ranges are approximate.")
    print("Identification using one peak is only a probable result.")


# ---------------- MAIN MENU ----------------

def main():
    while True:
        print("\n" + "=" * 55)
        print("       BT101 - ENGINEERING CHEMISTRY")
        print("             ASSIGNMENT PROJECT")
        print("=" * 55)

        print("1. Water Analysis and Hardness Calculation")
        print("2. Boiler Water Treatment and Softening")
        print("3. Lubricants and Viscosity Index")
        print("4. Polymer Classification")
        print("5. Electronic Configuration")
        print("6. Wavelength to Frequency Conversion")
        print("7. Beer-Lambert Law")
        print("8. IR Functional Group Identification")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ")

        assignments = {
            "1": assignment_1,
            "2": assignment_2,
            "3": assignment_3,
            "4": assignment_4,
            "5": assignment_5,
            "6": assignment_6,
            "7": assignment_7,
            "8": assignment_8
        }

        if choice == "9":
            print("\nThank you for using the BT101 Chemistry Project!")
            break

        elif choice in assignments:
            try:
                assignments[choice]()
            except ValueError:
                print("\nInvalid input! Please enter numeric values where required.")
            except ZeroDivisionError:
                print("\nCalculation error: division by zero.")

        else:
            print("\nInvalid choice! Please select between 1 and 9.")


# Start the project
main()
