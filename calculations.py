import re
from tkinter import *
import tkinter as tk
import matplotlib.pyplot as plt
import sympy
import numpy as np
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

from methods.bisection import bisection
from methods.false_position import false_position
from methods.secant import secant
from methods.newton_raphson import newton_raphson
from methods.simple_fixed_point_iteration import simple_fixed_point_iteration

from plot_methods.graph_bisection import plot_bisection_method
from plot_methods.graph_false_position import plot_false_position_method
from plot_methods.graph_newton_raphson import plot_newton_raphson_method
from plot_methods.graph_secant import plot_secant_method
from plot_methods.graph_simple_fixed_point_iteration import plot_simple_fixed_point_iteration

TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)

SAFE_LOCALS = {
    "x": sympy.Symbol("x"),
    "e": sympy.E,
    "E": sympy.E,
    "pi": sympy.pi,
    "π": sympy.pi,
    "sin": sympy.sin,
    "cos": sympy.cos,
    "tan": sympy.tan,
    "cot": sympy.cot,
    "log": sympy.log,
    "ln": sympy.log,
    "sqrt": sympy.sqrt,
    "exp": sympy.exp,
    "abs": sympy.Abs,
}


def parse_user_function(user_entry):
    # parse_expr supports implicit multiplication (e.g. 2x, x(x+1)) and ^ via convert_xor
    expr = parse_expr(
        user_entry,
        local_dict=SAFE_LOCALS,
        transformations=TRANSFORMATIONS,
        evaluate=True,
    )
    if not expr.free_symbols or SAFE_LOCALS["x"] not in expr.free_symbols:
        raise ValueError("Equation must contain x.")

    def f(x):
        value = expr.subs(SAFE_LOCALS["x"], x).evalf()
        return float(value)

    return f

def fields_error(result_label, error_label, info_label):
    result_label.config(text="Please fill all the fields", fg="red")
    error_label.config(text="")
    info_label.config(text="")
    return

def show_steps(steps_text, msg, root, clear_var):
    # close previous window if it exists
    if is_checked(clear_var):
        if hasattr(root, 'steps_window'):
            root.steps_window.destroy()

    steps_window = tk.Toplevel(root)
    steps_window.title("Steps of Iteration")
    steps_window.geometry("450x260")

    steps_label = Label(steps_window, text=steps_text, justify=LEFT)
    steps_label.pack()

    root.steps_window = steps_window

def is_checked(check_var):
    return check_var.get() == 1

def clear_results(result_label, error_label, info_label):
    result_label.config(text="")
    error_label.config(text="")
    info_label.config(text="")
    return

def calculate_root(root, method_var, expression_entry, tolerance_entry, max_iterations_entry,
                   a_entry, b_entry, result_label, error_label, info_label,
                   check_var, plot_var, clear_var):

    user_entry = ""

    try:
        method = method_var.get()
        user_entry = expression_entry.get()
        tolerance = float(tolerance_entry.get())
        max_iterations = int(max_iterations_entry.get())

        if tolerance < 0:
            raise Exception("Tolerance must be positive.")
        if max_iterations < 1:
            raise Exception("Max iterations must be greater than 0.")
        if max_iterations > 1000:
            raise Exception("Max iterations must be less than 1000.")
        if not user_entry:
            raise Exception("Please enter an equation.")

    except Exception as e:
        result_label.config(text=f"Error: {e}", fg="red")
        error_label.config(text="")
        info_label.config(text="")
        return

    if not user_entry or not tolerance or not max_iterations:
        fields_error(result_label, error_label, info_label)
        return

    try:
        f = parse_user_function(user_entry)
    except Exception as e:
        result_label.config(text=f"Error: Please enter a valid equation. ({e})", fg="red")
        error_label.config(text="")
        info_label.config(text="")
        return

    try:
        a = a_entry.get()
        b = b_entry.get()

        if method in ["Bisection", "False Position", "Secant"]:
            if not a or not b:
                fields_error(result_label, error_label, info_label)
                return
        else:
            if not a:
                fields_error(result_label, error_label, info_label)
                return

        a = float(a)
        b = float(b)

    except Exception as e:
        result_label.config(text=f"Error: {e}", fg="red")
        error_label.config(text="")
        info_label.config(text="")
        return

    steps_text = "Steps of Iteration:\n"

    if method == "Bisection":
        result, error, msg, steps_text = bisection(f, a, b, tolerance, max_iterations)
    elif method == "False Position":
        result, error, msg, steps_text = false_position(f, a, b, tolerance, max_iterations)
    elif method == "Secant":
        result, error, msg, steps_text = secant(f, a, b, tolerance, max_iterations)
    elif method == "Newton-Raphson":
        result, error, msg, steps_text = newton_raphson(f, a, tolerance, max_iterations)
    elif method == "Simple Fixed-Point Iteration":
        try:
            result, error, msg, steps_text = simple_fixed_point_iteration(
                f, a, tolerance, max_iterations
            )
            if abs(result) > 1e5 or abs(error) > 1e5:
                result_label.config(text="Overflow error: The result is too large", fg="red")
                error_label.config(text="")
                info_label.config(text="")
                return

            result = round(result, 6)
            error = round(error, 6)

        except OverflowError:
            result_label.config(text="Overflow error: Result too large", fg="red")
            error_label.config(text="")
            info_label.config(text="")
            return

    if result is None and error is None:
        result_label.config(text="No root found.", fg="red")
        error_label.config(text=f"Error: {msg}", fg="red")
    else:
        result_label.config(text=f"Root: {result:.6f}", fg="green")
        error_label.config(text=f"Error: {error:.6f}", fg="orange")
        info_label.config(text=msg)

        if is_checked(check_var):
            show_steps(steps_text, msg, root, clear_var)

        if is_checked(plot_var):
            if is_checked(clear_var):
                plt.close()

            if method == "Bisection":
                plot_bisection_method(f, a, b, max_iterations, tolerance)
            elif method == "False Position":
                plot_false_position_method(f, a, b, max_iterations, tolerance)
            elif method == "Secant":
                plot_secant_method(f, a, b, max_iterations, tolerance)
            elif method == "Newton-Raphson":
                plot_newton_raphson_method(f, a, max_iterations, tolerance)
            elif method == "Simple Fixed-Point Iteration":
                plot_simple_fixed_point_iteration(f, a, max_iterations, tolerance)