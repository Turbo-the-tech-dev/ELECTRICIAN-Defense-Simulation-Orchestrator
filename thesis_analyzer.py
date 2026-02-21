#!/usr/bin/env python3
"""
Thesis Analyzer for Defense Preparation
Analyzes thesis content to identify key technical areas for defense preparation
"""

import os
import re
import json
from typing import Dict, List, Tuple
from pathlib import Path

class ThesisAnalyzer:
    def __init__(self, thesis_path: str = None):
        """Initialize the thesis analyzer."""
        self.thesis_path = thesis_path
        self.content = ""
        self.chapters = {}
        self.key_technical_areas = []
        self.equations = []
        self.figures = []
        self.references = []
        
    def load_thesis(self, thesis_path: str = None):
        """Load thesis content from file or directory."""
        if thesis_path:
            self.thesis_path = thesis_path
            
        if not self.thesis_path:
            raise ValueError("No thesis path provided")
            
        if os.path.isdir(self.thesis_path):
            self._load_thesis_from_directory()
        elif os.path.isfile(self.thesis_path):
            self._load_thesis_from_file()
        else:
            raise ValueError(f"Thesis path does not exist: {self.thesis_path}")
    
    def _load_thesis_from_directory(self):
        """Load thesis from a directory containing multiple files."""
        for root, dirs, files in os.walk(self.thesis_path):
            for file in files:
                if file.endswith(('.tex', '.txt', '.md')):
                    filepath = os.path.join(root, file)
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        self.content += f"\n\n--- {file} ---\n\n{content}"
                        
    def _load_thesis_from_file(self):
        """Load thesis from a single file."""
        with open(self.thesis_path, 'r', encoding='utf-8') as f:
            self.content = f.read()
    
    def extract_chapters(self) -> Dict[str, str]:
        """Extract chapters from thesis content."""
        # Look for common chapter patterns
        chapter_patterns = [
            r'\\chapter{(.*?)}',
            r'\\section{(.*?)}',
            r'# (.*)',  # Markdown headers
            r'## (.*)',  # Markdown subheaders
            r'Chapter \d+:?\s*(.*)',  # Plain text chapters
        ]
        
        for pattern in chapter_patterns:
            matches = re.finditer(pattern, self.content, re.IGNORECASE)
            for match in matches:
                chapter_title = match.group(1)
                # Extract content following this chapter marker
                start_pos = match.end()
                # Find next chapter marker or end of content
                next_match = re.search(pattern, self.content[start_pos:])
                if next_match:
                    end_pos = start_pos + next_match.start()
                    chapter_content = self.content[start_pos:end_pos]
                else:
                    chapter_content = self.content[start_pos:]
                
                self.chapters[chapter_title] = chapter_content[:1000]  # Limit content
                
        return self.chapters
    
    def identify_technical_areas(self) -> List[str]:
        """Identify key technical areas in the thesis."""
        technical_keywords = [
            r'algorithm', r'method', r'approach', r'technique', r'framework',
            r'equation', r'model', r'simulation', r'experiment', r'analysis',
            r'optimization', r'control', r'feedback', r'stability', r'performance',
            r'efficiency', r'reliability', r'safety', r'robustness', r'accuracy',
            r'precision', r'bandwidth', r'gain', r'phase', r'frequency',
            r'impedance', r'voltage', r'current', r'power', r'energy',
            r'filter', r'amplifier', r'oscillator', r'modulator', r'demodulator',
            r'converter', r'inverter', r'rectifier', r'transformer', r'antenna',
            r'antialiasing', r'quantization', r'sampling', r'aliasing',
            r'convolution', r'correlation', r'fft', r'dft', r'z-transform',
            r'laplace', r'phasor', r'impulse', r'step', r'ramp',
            r'pole', r'zero', r'bode', r'nyquist', r'root locus',
            r'pid', r'controller', r'observer', r'estimator', r'kalman',
            r'neural', r'network', r'machine learning', r'artificial intelligence',
            r'fpga', r'asic', r'vhdl', r'verilog', r'embedded',
            r'sensor', r'actuator', r'microcontroller', r'processor',
            r'parallel', r'distributed', r'consensus', r'synchronization',
            r'communication', r'protocol', r'network', r'internet of things',
            r'cybersecurity', r'encryption', r'authentication', r'privacy',
            r'blockchain', r'quantum', r'photonics', r'optics', r'laser',
            r'semiconductor', r'transistor', r'diode', r'mosfet', r'bipolar',
            r'cmos', r'layout', r'parasitic', r'interconnect', r'crosstalk',
            r'thermal', r'cooling', r'packaging', r'reliability', r'aging',
            r'manufacturing', r'yield', r'testing', r'calibration', r'characterization'
        ]
        
        found_areas = set()
        content_lower = self.content.lower()
        
        for keyword in technical_keywords:
            if re.search(r'\b' + keyword + r'\b', content_lower):
                found_areas.add(keyword)
        
        self.key_technical_areas = list(found_areas)
        return self.key_technical_areas
    
    def extract_equations(self) -> List[str]:
        """Extract equations from thesis content."""
        equation_patterns = [
            r'\$(.*?)\$',  # Inline math
            r'\$\$(.*?)\$\$',  # Display math
            r'\\begin\{equation\}(.*?)\\end\{equation\}',  # LaTeX equations
            r'\\begin\{align\}(.*?)\\end\{align\}',  # LaTeX align
            r'\\begin\{eqnarray\}(.*?)\\end\{eqnarray\}',  # LaTeX eqnarray
        ]
        
        for pattern in equation_patterns:
            matches = re.findall(pattern, self.content, re.DOTALL)
            for match in matches:
                # Clean up the equation
                cleaned = re.sub(r'\s+', ' ', match.strip())
                if len(cleaned) > 5:  # Filter out very short matches
                    self.equations.append(cleaned)
        
        return self.equations
    
    def extract_figures(self) -> List[str]:
        """Extract figure references from thesis content."""
        figure_patterns = [
            r'Figure \d+',  # Plain text figures
            r'Table \d+',   # Tables too
            r'\\figure\{(.*?)\}',  # LaTeX figure commands
            r'\\includegraphics\{(.*?)\}',  # LaTeX graphics
            r'![\w\s]*\[(.*?)\]\((.*?)\)',  # Markdown images
        ]
        
        for pattern in figure_patterns:
            matches = re.findall(pattern, self.content)
            for match in matches:
                if isinstance(match, tuple):
                    self.figures.extend([m for m in match if m])
                else:
                    self.figures.append(match)
        
        return list(set(self.figures))  # Remove duplicates
    
    def extract_references(self) -> List[str]:
        """Extract references from thesis content."""
        reference_patterns = [
            r'\\cite\{(.*?)\}',  # LaTeX citations
            r'\[(\d+)\]',  # Numbered citations
            r'\[(\d+)-(\d+)\]',  # Range citations
            r'@(\w+)',  # BibTeX keys
        ]
        
        for pattern in reference_patterns:
            matches = re.findall(pattern, self.content)
            for match in matches:
                if isinstance(match, tuple):
                    self.references.extend([m for m in match if m])
                else:
                    self.references.append(match)
        
        return list(set(self.references))
    
    def analyze_complexity(self) -> Dict[str, int]:
        """Analyze the complexity of different aspects of the thesis."""
        complexity_metrics = {
            'mathematical_complexity': 0,
            'technical_depth': 0,
            'experimental_scope': 0,
            'novelty_score': 0,
            'validation_extent': 0
        }
        
        # Mathematical complexity based on equations and symbols
        math_indicators = [
            r'\\int', r'\\sum', r'\\prod', r'\\lim', r'\\partial',
            r'\\nabla', r'\\oint', r'\\infty', r'\\alpha', r'\\beta',
            r'\\gamma', r'\\delta', r'\\omega', r'\\lambda', r'\\sigma',
            r'\\phi', r'\\theta', r'\\psi', r'\\zeta', r'\\eta',
            r'\\hat\{', r'\\tilde\{', r'\\bar\{', r'\\vec\{',
            r'\\frac\{', r'\\sqrt\{', r'\\left\(', r'\\right\)',
            r'\\begin\{matrix\}', r'\\begin\{cases\}',
            r'\\mathcal\{', r'\\mathbb\{', r'\\mathfrak\{',
        ]
        
        content_lower = self.content.lower()
        for indicator in math_indicators:
            complexity_metrics['mathematical_complexity'] += len(re.findall(indicator, content_lower))
        
        # Technical depth based on technical terms
        complexity_metrics['technical_depth'] = len(self.key_technical_areas)
        
        # Experimental scope based on experimental terms
        exp_terms = ['experiment', 'measurement', 'test', 'validation', 'verification', 
                     'simulation', 'prototype', 'implementation', 'fabrication', 'characterization']
        for term in exp_terms:
            complexity_metrics['experimental_scope'] += len(re.findall(r'\b' + term + r'\b', content_lower))
        
        # Novelty score based on innovation terms
        novelty_terms = ['novel', 'new', 'original', 'innovation', 'breakthrough', 
                         'first', 'unique', 'proposed', 'developed', 'designed']
        for term in novelty_terms:
            complexity_metrics['novelty_score'] += len(re.findall(r'\b' + term + r'\b', content_lower))
        
        # Validation extent based on validation terms
        validation_terms = ['validated', 'verified', 'tested', 'compared', 'evaluated', 
                           'demonstrated', 'confirmed', 'proved', 'shown', 'established']
        for term in validation_terms:
            complexity_metrics['validation_extent'] += len(re.findall(r'\b' + term + r'\b', content_lower))
        
        return complexity_metrics
    
    def generate_analysis_report(self) -> str:
        """Generate a comprehensive analysis report."""
        report = []
        report.append("THESIS ANALYSIS REPORT")
        report.append("=" * 50)
        report.append("")
        
        report.append(f"Total Content Length: {len(self.content)} characters")
        report.append(f"Number of Chapters/Sections: {len(self.chapters)}")
        report.append(f"Number of Technical Areas Identified: {len(self.key_technical_areas)}")
        report.append(f"Number of Equations Found: {len(self.equations)}")
        report.append(f"Number of Figures/Tables Referenced: {len(self.figures)}")
        report.append(f"Number of References Cited: {len(self.references)}")
        report.append("")
        
        report.append("COMPLEXITY METRICS:")
        report.append("-" * 20)
        complexity = self.analyze_complexity()
        for metric, score in complexity.items():
            report.append(f"  {metric}: {score}")
        report.append("")
        
        report.append("KEY TECHNICAL AREAS:")
        report.append("-" * 20)
        for area in self.key_technical_areas[:10]:  # Show first 10
            report.append(f"  - {area}")
        if len(self.key_technical_areas) > 10:
            report.append(f"  ... and {len(self.key_technical_areas) - 10} more")
        report.append("")
        
        report.append("SAMPLE EQUATIONS:")
        report.append("-" * 20)
        for eq in self.equations[:5]:  # Show first 5
            report.append(f"  {eq[:100]}{'...' if len(eq) > 100 else ''}")
        if len(self.equations) > 5:
            report.append(f"  ... and {len(self.equations) - 5} more")
        report.append("")
        
        return "\n".join(report)

def main():
    """Example usage of the Thesis Analyzer."""
    print("ELECTRICIAN - Defense Simulation Orchestrator")
    print("Thesis Analyzer Tool\n")
    
    # Example usage (would normally load an actual thesis)
    analyzer = ThesisAnalyzer()
    
    # Since we don't have an actual thesis file, we'll create a sample analysis
    # In real usage, you would call:
    # analyzer.load_thesis("/path/to/thesis")
    
    # For demo purposes, let's simulate content
    sample_content = r"""
    Chapter 1: Introduction
    
    This thesis presents a novel approach to wide-bandgap semiconductor reliability.
    We propose a new physics-based lifetime prediction model for GaN-on-Si devices.
    
    The mathematical model is based on the following equation:
    $$I_D = I_S \left( e^{\frac{qV_D}{nkT}} - 1 \right)$$
    where $I_D$ is the diode current and $V_D$ is the diode voltage.
    
    Chapter 2: Literature Review
    
    Previous work has focused on empirical models. Our approach is fundamentally different.
    
    Chapter 3: Proposed Methodology
    
    We develop a multi-physics model that considers thermal cycling effects.
    The model incorporates the Arrhenius equation:
    $$k(T) = A \cdot e^{-\frac{E_a}{RT}}$$
    
    Figure 1 shows the experimental setup. Figure 2 illustrates the thermal model.
    
    Chapter 4: Experimental Validation
    
    We conducted extensive testing on 50 samples over 1000 hours.
    The results validate our theoretical predictions.
    
    Chapter 5: Conclusion
    
    Our method provides superior accuracy compared to existing approaches.
    """
    
    analyzer.content = sample_content
    analyzer.extract_chapters()
    analyzer.identify_technical_areas()
    analyzer.extract_equations()
    analyzer.extract_figures()
    analyzer.extract_references()
    
    report = analyzer.generate_analysis_report()
    print(report)

if __name__ == "__main__":
    main()