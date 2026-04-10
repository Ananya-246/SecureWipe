import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog, simpledialog
import subprocess
import json
import sys
import os
import platform

selected_path = None
wipe_type = None


# ---------------------------
# SAFE backend runner (SIMULATED)
# ---------------------------
def run_backend(args):
    print("[SIMULATION] Backend called:", args)
    messagebox.showinfo("Simulated", f"Would execute:\n{args}")


# ---------------------------
# SAFE script generator (NO DESTRUCTIVE COMMANDS)
# ---------------------------
def generate_wipe_script():
    script = """#!/bin/bash

echo "=============================="
echo " ZeroTrace Secure Mode (SAFE)"
echo "=============================="

echo "Listing disks..."
lsblk

echo ""
echo "WARNING: This is a SIMULATION SCRIPT"
echo "No actual disk wipe will occur."

echo ""
echo "Target selection required in real mode:"
echo "/dev/sdX or /dev/nvme0n1"

echo ""
echo "Steps (simulated):"
echo "1. Unmount partitions"
echo "2. Verify disk"
echo "3. Secure wipe (NOT EXECUTED HERE)"

echo ""
echo "Operation Completed (SIMULATION)"
"""

    os.makedirs("usb_payload", exist_ok=True)

    with open("usb_payload/wipe_script.sh", "w") as f:
        f.write(script)

    messagebox.showinfo(
        "SAFE Script Created",
        "Simulation wipe_script.sh created in 'usb_payload'.\n"
        "Use ONLY for demo purposes."
    )


# ---------------------------
# TARGET SELECTION (BUTTON ONLY)
# ---------------------------
def select_file():
    global selected_path, wipe_type
    wipe_type = "file"
    selected_path = filedialog.askopenfilename()
    path_label.config(text=f"File: {selected_path}" if selected_path else "No file selected")


def select_folder():
    global selected_path, wipe_type
    wipe_type = "folder"
    selected_path = filedialog.askdirectory()
    path_label.config(text=f"Folder: {selected_path}" if selected_path else "No folder selected")


def select_drive():
    global selected_path, wipe_type
    wipe_type = "drive"

    drives = []

    if platform.system() == "Windows":
        drives = ["\\\\.\\PhysicalDrive0", "\\\\.\\PhysicalDrive1"]
    else:
        try:
            result = subprocess.check_output("lsblk -d -o NAME", shell=True).decode()
            for line in result.split("\n")[1:]:
                if line.strip():
                    drives.append(f"/dev/{line.strip()}")
        except:
            pass

    if not drives:
        messagebox.showerror("Error", "No drives found")
        return

    drive = simpledialog.askstring("Select Drive", "\n".join(drives))
    if drive:
        selected_path = drive
        path_label.config(text=f"Drive: {drive}")


def select_ssd():
    global wipe_type, selected_path
    wipe_type = "ssd"
    selected_path = None
    path_label.config(text="SSD selected (requires secure boot mode)")


def select_hidden():
    global wipe_type, selected_path
    wipe_type = "hidden"
    selected_path = None
    path_label.config(text="Hidden area selected (HPA/DCO simulated)")


# ---------------------------
# MAIN EXECUTION FLOW
# ---------------------------
def run_wipe():
    global selected_path, wipe_type

    if not wipe_type:
        messagebox.showerror("Error", "Select target first")
        return

    method = method_var.get()
    mode = mode_var.get()

    if wipe_type in ["file", "folder", "drive"] and not selected_path:
        messagebox.showerror("Error", "Select valid target")
        return

    if not method or not mode:
        messagebox.showerror("Error", "Select method + mode")
        return

    # ---------------------------
    # SAFE SSD / HIDDEN FLOW
    # ---------------------------
    if wipe_type in ["ssd", "hidden"]:
        generate_wipe_script()

        messagebox.showinfo(
            "Secure Mode Flow",
            "Step 1: Copy script to USB\n"
            "Step 2: Boot Ubuntu USB\n"
            "Step 3: Run script manually\n\n"
            "NOTE: This is SIMULATION ONLY"
        )
        return

    # ---------------------------
    # NORMAL FILE/FOLDER/DRIVE FLOW
    # ---------------------------
    confirm = messagebox.askyesno(
        "Confirm Operation",
        f"Target: {selected_path}\nMethod: {method}\nMode: {mode}\n\nProceed?"
    )

    if not confirm:
        return

    run_backend(["ZeroTrace", selected_path, method, mode])

    messagebox.showinfo("Done", "Simulated wipe completed")


# ---------------------------
# UI
# ---------------------------
root = tk.Tk()
root.title("ZeroTrace Secure Wipe (SAFE DEMO)")
root.geometry("520x560")

tk.Label(root, text="ZeroTrace Secure Wipe Tool", font=("Arial", 14)).pack(pady=10)


# TARGET BUTTONS
tk.Label(root, text="Select Target").pack()

tk.Button(root, text="File", width=25, command=select_file).pack(pady=2)
tk.Button(root, text="Folder", width=25, command=select_folder).pack(pady=2)
tk.Button(root, text="Drive / USB", width=25, command=select_drive).pack(pady=2)
tk.Button(root, text="SSD (Advanced)", width=25, command=select_ssd).pack(pady=2)
tk.Button(root, text="Hidden Area (HPA/DCO)", width=25, command=select_hidden).pack(pady=2)


path_label = tk.Label(root, text="No selection", wraplength=450)
path_label.pack(pady=10)


# METHOD
method_var = tk.StringVar()
tk.Label(root, text="Select Method").pack()

tk.Radiobutton(root, text="Clear (Fast)", variable=method_var, value="clear").pack()
tk.Radiobutton(root, text="Purge (Secure)", variable=method_var, value="purge").pack()


# MODE
mode_var = tk.StringVar()
tk.Label(root, text="Select Mode").pack()

tk.Radiobutton(root, text="Wipe", variable=mode_var, value="wipe").pack()
tk.Radiobutton(root, text="Overwrite", variable=mode_var, value="overwrite").pack()


# RUN BUTTON
tk.Button(
    root,
    text="Start Secure Operation",
    command=run_wipe,
    height=2,
    width=30
).pack(pady=20)


root.mainloop()