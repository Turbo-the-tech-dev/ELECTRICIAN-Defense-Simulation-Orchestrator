#!/usr/bin/env python3
"""
Derivation Helper for Defense Preparation
Provides technical derivations and mathematical proofs for complex concepts
"""

import sympy as sp
import numpy as np
from typing import Dict, List, Tuple, Union
from sympy.physics.units import *
from sympy.physics.units.systems import SI

class DerivationHelper:
    def __init__(self):
        """Initialize the derivation helper."""
        self.common_variables = self._define_common_variables()
        self.derivation_library = self._load_derivation_library()
    
    def _define_common_variables(self):
        """Define common symbolic variables for electrical engineering."""
        # Time and frequency domain
        t, s, omega, f = sp.symbols('t s omega f', real=True)
        
        # Electrical quantities
        v, i, p, w = sp.symbols('v i p w', real=True)  # voltage, current, power, energy
        V, I, P, S, Z, Y = sp.symbols('V I P S Z Y', complex=True)  # Phasors
        R, L, C = sp.symbols('R L C', positive=True, real=True)  # Circuit elements
        
        # Physical constants
        q, k, T, epsilon_0, mu_0 = sp.symbols('q k T epsilon_0 mu_0', positive=True, real=True)
        
        # Control system variables
        G, H, T_sys = sp.symbols('G H T_sys', complex=True)  # Transfer functions
        zeta, omega_n, omega_d = sp.symbols('zeta omega_n omega_d', positive=True, real=True)  # Second-order system
        
        # Power system variables
        V_rms, I_rms, theta_v, theta_i = sp.symbols('V_rms I_rms theta_v theta_i', real=True)
        
        return {
            'time_freq': (t, s, omega, f),
            'electrical': (v, i, p, w, V, I, P, S, Z, Y),
            'elements': (R, L, C),
            'physical': (q, k, T, epsilon_0, mu_0),
            'control': (G, H, T_sys, zeta, omega_n, omega_d),
            'power': (V_rms, I_rms, theta_v, theta_i)
        }
    
    def _load_derivation_library(self) -> Dict[str, Dict]:
        """Load a library of common derivations."""
        return {
            "rc_circuit_step_response": {
                "title": "RC Circuit Step Response",
                "description": "Derivation of voltage across capacitor in RC circuit with step input",
                "formula": "v_C(t) = V_s(1 - e^(-t/RC))",
                "derivation_steps": [
                    "1. Apply Kirchhoff's Voltage Law: V_s = v_R + v_C",
                    "2. Use element relations: v_R = iR and i = C(dv_C/dt)",
                    "3. Substitute: V_s = RC(dv_C/dt) + v_C",
                    "4. Rearrange: dv_C/dt + (1/RC)v_C = V_s/RC",
                    "5. Solve first-order ODE with initial condition v_C(0) = 0",
                    "6. Result: v_C(t) = V_s(1 - e^(-t/RC))"
                ]
            },
            "rl_circuit_current": {
                "title": "RL Circuit Current Response",
                "description": "Derivation of current in RL circuit with step voltage input",
                "formula": "i_L(t) = (V_s/R)(1 - e^(-Rt/L))",
                "derivation_steps": [
                    "1. Apply Kirchhoff's Voltage Law: V_s = v_R + v_L",
                    "2. Use element relations: v_R = iR and v_L = L(di/dt)",
                    "3. Substitute: V_s = Ri + L(di/dt)",
                    "4. Rearrange: di/dt + (R/L)i = V_s/L",
                    "5. Solve first-order ODE with initial condition i(0) = 0",
                    "6. Result: i(t) = (V_s/R)(1 - e^(-Rt/L))"
                ]
            },
            "second_order_system": {
                "title": "Second-Order System Response",
                "description": "Standard form of second-order system and its response",
                "formula": "s^2 + 2ζω_n s + ω_n^2 = 0",
                "derivation_steps": [
                    "1. General form: a_2(d^2y/dt^2) + a_1(dy/dt) + a_0y = f(t)",
                    "2. Divide by a_2: (d^2y/dt^2) + (a_1/a_2)(dy/dt) + (a_0/a_2)y = f(t)/a_2",
                    "3. Define: ω_n^2 = a_0/a_2 and 2ζω_n = a_1/a_2",
                    "4. Standard form: (d^2y/dt^2) + 2ζω_n(dy/dt) + ω_n^2 y = f(t)/a_2",
                    "5. Characteristic equation: s^2 + 2ζω_n s + ω_n^2 = 0",
                    "6. Roots: s = -ζω_n ± ω_n√(ζ^2 - 1)"
                ]
            },
            "laplace_transforms": {
                "title": "Common Laplace Transforms",
                "description": "Key Laplace transform pairs for circuit analysis",
                "formula": "F(s) = ∫₀^∞ f(t)e^(-st) dt",
                "derivation_steps": [
                    "1. Definition: L{f(t)} = F(s) = ∫₀^∞ f(t)e^(-st) dt",
                    "2. Unit step: L{u(t)} = ∫₀^∞ 1·e^(-st) dt = 1/s",
                    "3. Exponential: L{e^(-at)} = ∫₀^∞ e^(-at)e^(-st) dt = 1/(s+a)",
                    "4. Sinusoid: L{sin(ωt)} = ω/(s² + ω²), L{cos(ωt)} = s/(s² + ω²)",
                    "5. Derivative: L{df/dt} = sF(s) - f(0), L{d²f/dt²} = s²F(s) - sf(0) - f'(0)"
                ]
            },
            "fourier_series": {
                "title": "Fourier Series Representation",
                "description": "Decomposition of periodic signals into sinusoids",
                "formula": "f(t) = a₀ + Σ[aₙcos(nω₀t) + bₙsin(nω₀t)]",
                "derivation_steps": [
                    "1. For periodic function f(t) with period T, ω₀ = 2π/T",
                    "2. DC component: a₀ = (1/T)∫₀^T f(t) dt",
                    "3. Cosine coefficients: aₙ = (2/T)∫₀^T f(t)cos(nω₀t) dt",
                    "4. Sine coefficients: bₙ = (2/T)∫₀^T f(t)sin(nω₀t) dt",
                    "5. Complex form: cₙ = (1/T)∫₀^T f(t)e^(-jnω₀t) dt",
                    "6. Result: f(t) = Σ cₙe^(jnω₀t) for n=-∞ to ∞"
                ]
            },
            "maxwell_equations": {
                "title": "Maxwell's Equations",
                "description": "Foundation of electromagnetic field theory",
                "formula": "∇×E = -∂B/∂t",
                "derivation_steps": [
                    "1. Gauss's Law: ∇·D = ρ (Electric flux through closed surface)",
                    "2. Gauss's Law for Magnetism: ∇·B = 0 (No magnetic monopoles)",
                    "3. Faraday's Law: ∇×E = -∂B/∂t (Changing B-field induces E-field)",
                    "4. Ampère-Maxwell Law: ∇×H = J + ∂D/∂t (Current and changing E-field induce H-field)",
                    "5. Constitutive Relations: D = εE, B = μH, J = σE",
                    "6. These form the basis for electromagnetic wave propagation"
                ]
            },
            "transfer_function": {
                "title": "Transfer Function Derivation",
                "description": "From differential equation to transfer function",
                "formula": "H(s) = Y(s)/X(s)",
                "derivation_steps": [
                    "1. Start with linear ODE: aₙy^(n) + ... + a₁ẏ + a₀y = bₘx^(m) + ... + b₁ẋ + b₀x",
                    "2. Take Laplace transform assuming zero initial conditions",
                    "3. Apply derivative property: L{df/dt} = sF(s)",
                    "4. Result: (aₙs^n + ... + a₁s + a₀)Y(s) = (bₘs^m + ... + b₁s + b₀)X(s)",
                    "5. Transfer function: H(s) = Y(s)/X(s) = (bₘs^m + ... + b₁s + b₀)/(aₙs^n + ... + a₁s + a₀)"
                ]
            },
            "pid_controller": {
                "title": "PID Controller Transfer Function",
                "description": "Mathematical representation of proportional-integral-derivative control",
                "formula": "G_c(s) = K_p + K_i/s + K_d s",
                "derivation_steps": [
                    "1. Time-domain PID: u(t) = K_p e(t) + K_i ∫e(t)dt + K_d de(t)/dt",
                    "2. Take Laplace transform: U(s) = K_p E(s) + K_i E(s)/s + K_d s E(s)",
                    "3. Factor out E(s): U(s) = [K_p + K_i/s + K_d s] E(s)",
                    "4. Transfer function: G_c(s) = U(s)/E(s) = K_p + K_i/s + K_d s",
                    "5. Alternative form: G_c(s) = K_p (1 + 1/(τ_i s) + τ_d s) where τ_i = K_p/K_i, τ_d = K_d/K_p"
                ]
            }
        }
    
    def get_derivation(self, topic: str) -> Dict[str, str]:
        """Get a specific derivation by topic."""
        topic_lower = topic.lower().replace(' ', '_').replace('-', '_')
        
        for key, derivation in self.derivation_library.items():
            if topic_lower in key or topic_lower in derivation['title'].lower():
                return derivation
        
        return None
    
    def list_derivations(self) -> List[str]:
        """List all available derivations."""
        return list(self.derivation_library.keys())
    
    def derive_rc_circuit(self, R_val=None, C_val=None) -> Dict[str, Union[str, object]]:
        """Symbolic derivation of RC circuit step response."""
        t, s = self.common_variables['time_freq'][0], self.common_variables['time_freq'][1]
        R, C, V_s = self.common_variables['elements'][0], self.common_variables['elements'][2], sp.Symbol('V_s', real=True)
        
        # Differential equation: RC dv_C/dt + v_C = V_s
        v_C = sp.Function('v_C')(t)
        diff_eq = sp.Eq(R*C*sp.Derivative(v_C, t) + v_C, V_s)
        
        # Solve with initial condition v_C(0) = 0
        solution = sp.dsolve(diff_eq, v_C, ics={v_C.subs(t, 0): 0})
        
        # Simplified form
        v_C_sol = sp.simplify(solution.rhs)
        
        # Laplace domain equivalent
        V_C_s = sp.laplace_transform(v_C_sol, t, s, noconds=True)
        
        return {
            "differential_equation": diff_eq,
            "solution": solution,
            "time_domain_solution": v_C_sol,
            "laplace_domain": V_C_s,
            "time_constant": R*C,
            "description": "RC circuit step response: voltage across capacitor rises exponentially to V_s with time constant RC"
        }
    
    def derive_rl_circuit(self) -> Dict[str, Union[str, object]]:
        """Symbolic derivation of RL circuit step response."""
        t, s = self.common_variables['time_freq'][0], self.common_variables['time_freq'][1]
        R, L, V_s = self.common_variables['elements'][0], self.common_variables['elements'][1], sp.Symbol('V_s', real=True)
        
        # Differential equation: L di/dt + Ri = V_s
        i_L = sp.Function('i_L')(t)
        diff_eq = sp.Eq(L*sp.Derivative(i_L, t) + R*i_L, V_s)
        
        # Solve with initial condition i_L(0) = 0
        solution = sp.dsolve(diff_eq, i_L, ics={i_L.subs(t, 0): 0})
        
        # Simplified form
        i_L_sol = sp.simplify(solution.rhs)
        
        return {
            "differential_equation": diff_eq,
            "solution": solution,
            "time_domain_solution": i_L_sol,
            "time_constant": L/R,
            "description": "RL circuit step response: current rises exponentially to V_s/R with time constant L/R"
        }
    
    def derive_second_order_system(self, zeta_val=None, omega_n_val=None) -> Dict[str, Union[str, object]]:
        """Symbolic derivation of second-order system characteristics."""
        s = self.common_variables['time_freq'][1]
        zeta, omega_n = self.common_variables['control'][3], self.common_variables['control'][4]
        
        # Standard form: s^2 + 2*zeta*omega_n*s + omega_n^2
        char_eq = s**2 + 2*zeta*omega_n*s + omega_n**2
        
        # Roots of characteristic equation
        roots = sp.solve(char_eq, s)
        
        # Damping cases
        damping_info = {
            "underdamped": "0 < ζ < 1, complex conjugate roots",
            "critically_damped": "ζ = 1, repeated real roots",
            "overdamped": "ζ > 1, distinct real roots"
        }
        
        return {
            "characteristic_equation": char_eq,
            "roots": roots,
            "damping_info": damping_info,
            "natural_frequency": omega_n,
            "damping_ratio": zeta,
            "description": "Second-order system behavior depends on damping ratio ζ and natural frequency ω_n"
        }
    
    def derive_transfer_function(self, numerator_coeffs: List[float], denominator_coeffs: List[float]) -> Dict[str, object]:
        """Derive transfer function from coefficient vectors."""
        s = self.common_variables['time_freq'][1]
        
        # Create polynomials from coefficients
        num_poly = sum(coef * s**(len(numerator_coeffs)-1-i) for i, coef in enumerate(numerator_coeffs))
        den_poly = sum(coef * s**(len(denominator_coeffs)-1-i) for i, coef in enumerate(denominator_coeffs))
        
        # Transfer function
        H_s = num_poly / den_poly
        
        # Find poles and zeros
        poles = sp.solve(den_poly, s)
        zeros = sp.solve(num_poly, s)
        
        return {
            "transfer_function": H_s,
            "numerator": num_poly,
            "denominator": den_poly,
            "poles": poles,
            "zeros": zeros,
            "order": max(len(numerator_coeffs), len(denominator_coeffs)) - 1
        }
    
    def generate_latex_formulas(self, topic: str) -> str:
        """Generate LaTeX code for a specific derivation."""
        derivation = self.get_derivation(topic)
        if not derivation:
            return f"Derivation for '{topic}' not found."
        
        latex_parts = []
        latex_parts.append("\\documentclass{article}")
        latex_parts.append("\\usepackage{amsmath}")
        latex_parts.append("\\usepackage{amsfonts}")
        latex_parts.append("\\usepackage{physics}")
        latex_parts.append("\\title{" + derivation['title'] + "}")
        latex_parts.append("\\begin{document}")
        latex_parts.append("\\maketitle")
        latex_parts.append("\\section{Introduction}")
        latex_parts.append(derivation['description'])
        latex_parts.append("\\section{Mathematical Derivation}")
        
        for step in derivation['derivation_steps']:
            # Convert to LaTeX format
            step_latex = step.replace('_', '\\_')
            step_latex = step_latex.replace('^', '\\^{}')
            # Simple conversion for common math expressions
            step_latex = step_latex.replace('ζ', '\\zeta')
            step_latex = step_latex.replace('ω', '\\omega')
            step_latex = step_latex.replace('α', '\\alpha')
            step_latex = step_latex.replace('β', '\\beta')
            step_latex = step_latex.replace('Δ', '\\Delta')
            step_latex = step_latex.replace('∫', '\\int')
            step_latex = step_latex.replace('∑', '\\sum')
            step_latex = step_latex.replace('∞', '\\infty')
            step_latex = step_latex.replace('∂', '\\partial')
            step_latex = step_latex.replace('∇', '\\nabla')
            step_latex = step_latex.replace('·', '\\cdot')
            step_latex = step_latex.replace('×', '\\times')
            step_latex = step_latex.replace('≤', '\\leq')
            step_latex = step_latex.replace('≥', '\\geq')
            step_latex = step_latex.replace('≠', '\\neq')
            step_latex = step_latex.replace('≈', '\\approx')
            step_latex = step_latex.replace('→', '\\to')
            step_latex = step_latex.replace('⇒', '\\Rightarrow')
            step_latex = step_latex.replace('⇔', '\\Leftrightarrow')
            
            latex_parts.append("\\begin{enumerate}")
            latex_parts.append("\\item " + step_latex)
            latex_parts.append("\\end{enumerate}")
        
        latex_parts.append("\\section{Final Result}")
        formula_latex = derivation['formula'].replace('_', '\\_').replace('^', '\\^{}')
        formula_latex = formula_latex.replace('ζ', '\\zeta').replace('ω', '\\omega')
        latex_parts.append("\\begin{equation}")
        latex_parts.append(formula_latex)
        latex_parts.append("\\end{equation}")
        latex_parts.append("\\end{document}")
        
        return "\n".join(latex_parts)
    
    def explain_control_stability(self) -> str:
        """Provide explanation of control system stability concepts."""
        explanation = []
        explanation.append("CONTROL SYSTEM STABILITY EXPLANATION")
        explanation.append("=" * 40)
        explanation.append("")
        
        explanation.append("1. Bounded-Input Bounded-Output (BIBO) Stability:")
        explanation.append("   A system is BIBO stable if every bounded input produces a bounded output.")
        explanation.append("   For LTI systems, this occurs when all poles of the transfer function lie in the left half-plane.")
        explanation.append("")
        
        explanation.append("2. Routh-Hurwitz Criterion:")
        explanation.append("   A method to determine stability without explicitly finding roots.")
        explanation.append("   Construct the Routh array from the characteristic polynomial coefficients.")
        explanation.append("   The system is stable if all elements in the first column have the same sign.")
        explanation.append("")
        
        explanation.append("3. Nyquist Stability Criterion:")
        explanation.append("   Based on Cauchy's argument principle from complex analysis.")
        explanation.append("   Plot the frequency response of the open-loop transfer function.")
        explanation.append("   Count encirclements of the critical point (-1, j0) to determine closed-loop stability.")
        explanation.append("")
        
        explanation.append("4. Root Locus Method:")
        explanation.append("   Graphical technique showing how closed-loop poles move as a parameter varies.")
        explanation.append("   Provides insight into transient response and stability margins.")
        explanation.append("")
        
        explanation.append("5. Lyapunov Stability:")
        explanation.append("   A more general approach applicable to nonlinear systems.")
        explanation.append("   Find a Lyapunov function V(x) that is positive definite with negative definite derivative.")
        explanation.append("")
        
        return "\n".join(explanation)

def main():
    """Example usage of the Derivation Helper."""
    print("ELECTRICIAN - Defense Simulation Orchestrator")
    print("Derivation Helper Tool\n")
    
    helper = DerivationHelper()
    
    print("Available derivations:")
    for derivation in helper.list_derivations():
        print(f"  - {derivation}")
    print()
    
    # Example: Get RC circuit derivation
    rc_deriv = helper.get_derivation("rc circuit")
    if rc_deriv:
        print(f"RC Circuit Derivation: {rc_deriv['title']}")
        print(f"Formula: {rc_deriv['formula']}")
        print("Steps:")
        for step in rc_deriv['derivation_steps'][:3]:  # Show first 3 steps
            print(f"  {step}")
        print()
    
    # Example: Symbolic derivation
    print("Symbolic RC Circuit Solution:")
    rc_result = helper.derive_rc_circuit()
    print(f"Differential Equation: {rc_result['differential_equation']}")
    print(f"Solution: {rc_result['time_domain_solution']}")
    print(f"Time Constant: {rc_result['time_constant']}")
    print()
    
    # Example: Control system stability explanation
    print(helper.explain_control_stability())

if __name__ == "__main__":
    main()