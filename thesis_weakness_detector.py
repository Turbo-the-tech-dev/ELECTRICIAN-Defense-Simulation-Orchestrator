#!/usr/bin/env python3
"""
Thesis Weakness Detector
Identifies potential vulnerabilities in thesis content that committee members might target
"""

import re
from typing import Dict, List, Tuple
from collections import Counter
from thesis_analyzer import ThesisAnalyzer

class ThesisWeaknessDetector:
    def __init__(self, thesis_analyzer: ThesisAnalyzer = None):
        """Initialize the weakness detector."""
        self.analyzer = thesis_analyzer or ThesisAnalyzer()
        self.weakness_patterns = self._define_weakness_patterns()
        self.warning_indicators = self._define_warning_indicators()
    
    def _define_weakness_patterns(self) -> Dict[str, List[str]]:
        """Define patterns that indicate potential weaknesses."""
        return {
            "methodology": [
                r'we assume',
                r'we approximated',
                r'we simplified',
                r'for simplicity',
                r'we neglect',
                r'ignored for brevity',
                r'outside the scope',
                r'future work',
                r'will be investigated',
                r'further study needed',
                r'potential limitation',
                r'known limitation',
                r'possible drawback',
                r'one drawback',
                r'major limitation'
            ],
            "validation": [
                r'small sample size',
                r'limited testing',
                r'preliminary results',
                r'initial investigation',
                r'early stage',
                r'proof of concept',
                r'feasibility study',
                r'without loss of generality',
                r'under ideal conditions',
                r'in a controlled environment',
                r'further validation needed',
                r'needs verification',
                r'not extensively tested',
                r'based on simulation only',
                r'experimental validation'
            ],
            "literature": [
                r'little work',
                r'few studies',
                r'limited research',
                r'no previous work',
                r'novel approach',
                r'first attempt',
                r'has not been studied',
                r'not well understood',
                r'poorly documented',
                r'insufficient attention',
                r'neglected area',
                r'underexplored',
                r'underresearched'
            ],
            "statistics": [
                r'informal observation',
                r'qualitative assessment',
                r'rough estimate',
                r'approximate value',
                r'about',
                r'around',
                r'approximately',
                r'roughly',
                r'fairly',
                r'relatively',
                r'somewhat',
                r'quite',
                r'very',
                r'extremely',
                r'highly'
            ]
        }
    
    def _define_warning_indicators(self) -> List[str]:
        """Define specific warning phrases that indicate weaknesses."""
        return [
            # Uncertainty indicators
            'may be', 'might be', 'could be', 'possibly', 'potentially', 
            'likely', 'perhaps', 'seems to', 'appears to', 'tends to',
            
            # Deflection indicators
            'beyond the scope', 'left for future', 'not considered', 
            'not addressed', 'not discussed', 'not covered',
            
            # Weak evidence indicators
            'we believe', 'we think', 'it seems', 'appears that', 
            'suggests that', 'indicates that', 'may suggest',
            
            # Conditional indicators
            'if and only if', 'provided that', 'assuming that', 
            'given that', 'subject to', 'dependent on'
        ]
    
    def detect_weaknesses(self, content: str = None) -> Dict[str, List[Tuple[str, int, str]]]:
        """Detect weaknesses in the thesis content."""
        if content is None:
            content = self.analyzer.content
        
        weaknesses = {}
        
        # Check for each category of weakness patterns
        for category, patterns in self.weakness_patterns.items():
            found_weaknesses = []
            
            for pattern in patterns:
                matches = list(re.finditer(pattern, content, re.IGNORECASE))
                for match in matches:
                    # Get context around the match
                    start = max(0, match.start() - 100)
                    end = min(len(content), match.end() + 100)
                    context = content[start:end].strip()
                    
                    found_weaknesses.append((
                        match.group(0),
                        match.start(),
                        context
                    ))
            
            weaknesses[category] = found_weaknesses
        
        # Also check for warning indicators
        warning_weaknesses = []
        for indicator in self.warning_indicators:
            matches = list(re.finditer(r'\b' + re.escape(indicator) + r'\b', content, re.IGNORECASE))
            for match in matches:
                start = max(0, match.start() - 100)
                end = min(len(content), match.end() + 100)
                context = content[start:end].strip()
                
                warning_weaknesses.append((
                    match.group(0),
                    match.start(),
                    context
                ))
        
        weaknesses['warnings'] = warning_weaknesses
        
        return weaknesses
    
    def analyze_citation_patterns(self) -> Dict[str, any]:
        """Analyze citation patterns that might indicate weaknesses."""
        content = self.analyzer.content
        
        analysis = {
            'self_citations': 0,
            'recent_citations': 0,
            'author_citations': Counter(),
            'citation_density': 0.0,
            'uncited_sections': []
        }
        
        # Count self citations (may indicate limited external validation)
        self_citation_patterns = [
            r'our previous work',
            r'in our earlier paper',
            r'as we showed',
            r'we demonstrated',
            r'our method',
            r'our approach',
            r'our technique'
        ]
        
        for pattern in self_citation_patterns:
            matches = len(re.findall(pattern, content, re.IGNORECASE))
            analysis['self_citations'] += matches
        
        # Count citation markers (rough citation density)
        citation_markers = re.findall(r'\\cite\{[^}]+\}|\\ref\{[^}]+\}|\[[0-9, -]+\]', content)
        analysis['citation_density'] = len(citation_markers) / max(1, len(content.split()))
        
        # Identify sections that might be under-cited
        # Look for technical sections that lack citations
        technical_section_patterns = [
            r'\\section\{Method|\\section\{Approach|\\section\{Technique',
            r'proposed method|novel approach|new technique',
            r'we propose|we develop|we introduce'
        ]
        
        for pattern in technical_section_patterns:
            matches = list(re.finditer(pattern, content, re.IGNORECASE))
            for match in matches:
                # Check if this section has citations nearby
                section_start = match.start()
                section_end = min(len(content), section_start + 500)  # Look ahead 500 chars
                section_text = content[section_start:section_end]
                
                if not re.search(r'\\cite|references|bibliography', section_text, re.IGNORECASE):
                    analysis['uncited_sections'].append(section_text[:100] + "...")
        
        return analysis
    
    def generate_weakness_report(self) -> str:
        """Generate a comprehensive weakness report."""
        weaknesses = self.detect_weaknesses()
        citation_analysis = self.analyze_citation_patterns()
        
        report = []
        report.append("THESIS WEAKNESS ANALYSIS REPORT")
        report.append("=" * 50)
        report.append("")
        
        # Summarize findings
        total_weaknesses = sum(len(weaknesses[cat]) for cat in weaknesses)
        report.append(f"Total Potential Weaknesses Identified: {total_weaknesses}")
        report.append(f"Self-Citations Detected: {citation_analysis['self_citations']}")
        report.append(f"Citation Density: {citation_analysis['citation_density']:.4f}")
        report.append("")
        
        # Detail each category
        for category, items in weaknesses.items():
            if items:
                report.append(f"{category.upper()} WEAKNESSES:")
                report.append("-" * 30)
                
                for i, (match, pos, context) in enumerate(items[:10]):  # Show first 10
                    report.append(f"{i+1}. Pattern: '{match}'")
                    report.append(f"   Context: ...{context}...")
                    report.append("")
                
                if len(items) > 10:
                    report.append(f"   ... and {len(items) - 10} more")
                report.append("")
        
        # Citation analysis
        if citation_analysis['uncited_sections']:
            report.append("SECTIONS WITH POTENTIAL CITATION ISSUES:")
            report.append("-" * 45)
            for i, section in enumerate(citation_analysis['uncited_sections'][:5]):
                report.append(f"{i+1}. {section}")
            report.append("")
        
        # Recommendations
        report.append("RECOMMENDATIONS FOR STRENGTHENING:")
        report.append("-" * 35)
        
        if weaknesses['methodology']:
            report.append("• Address methodological assumptions more rigorously")
            report.append("• Justify simplifications and approximations")
        
        if weaknesses['validation']:
            report.append("• Strengthen experimental validation")
            report.append("• Increase sample sizes if applicable")
            report.append("• Add more comprehensive testing scenarios")
        
        if citation_analysis['self_citations'] > 5:  # Arbitrary threshold
            report.append("• Diversify citations beyond self-work")
            report.append("• Include more external validation sources")
        
        if citation_analysis['uncited_sections']:
            report.append("• Add appropriate citations to technical sections")
            report.append("• Reference relevant prior work in uncited areas")
        
        report.append("• Prepare detailed responses for identified weaknesses")
        report.append("• Develop contingency plans for potential questions")
        
        return "\n".join(report)
    
    def prioritize_weaknesses(self) -> List[Tuple[str, str, int]]:
        """Prioritize weaknesses by potential impact."""
        weaknesses = self.detect_weaknesses()
        
        # Assign priority scores based on category and frequency
        priority_mapping = {
            'methodology': 10,
            'validation': 9,
            'statistics': 8,
            'literature': 7,
            'warnings': 6
        }
        
        prioritized = []
        
        for category, items in weaknesses.items():
            priority_score = priority_mapping.get(category, 5)
            for match, pos, context in items:
                prioritized.append((category, match, priority_score))
        
        # Sort by priority score (descending)
        prioritized.sort(key=lambda x: x[2], reverse=True)
        
        return prioritized

def main():
    """Example usage of the Thesis Weakness Detector."""
    print("ELECTRICIAN - Defense Simulation Orchestrator")
    print("Thesis Weakness Detector Tool\n")
    
    # Sample thesis content with potential weaknesses
    sample_content = r"""
    This thesis presents a novel approach to wide-bandgap semiconductor reliability.
    We propose a new physics-based lifetime prediction model for GaN-on-Si devices.
    
    We assume ideal conditions for our model, and neglect parasitic effects for simplicity.
    Our method is based on preliminary results from a small sample size of 10 devices.
    Further validation is needed to confirm our findings.
    
    Limited testing was conducted under controlled laboratory conditions.
    The results are based on simulation only, with experimental validation left for future work.
    
    Little work has been done in this area, making our approach the first attempt.
    We believe our method offers significant improvements, though further study is needed.
    The model may be sensitive to temperature variations, which we approximated.
    
    In our previous work, we demonstrated similar approaches. Our technique shows promise.
    More research will be investigated in future work to address the known limitations.
    """
    
    # Initialize analyzer and detector
    analyzer = ThesisAnalyzer()
    analyzer.content = sample_content
    
    detector = ThesisWeaknessDetector(analyzer)
    
    # Generate report
    report = detector.generate_weakness_report()
    print(report)
    
    print("\n" + "="*50)
    print("PRIORITIZED WEAKNESSES:")
    print("="*50)
    
    prioritized = detector.prioritize_weaknesses()
    for i, (category, pattern, score) in enumerate(prioritized[:10], 1):  # Top 10
        print(f"{i}. [{category.upper()}, Priority: {score}] '{pattern}'")

if __name__ == "__main__":
    main()