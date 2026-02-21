#!/usr/bin/env python3
"""
Question Generator for Defense Preparation
AI-powered tool to generate challenging questions based on thesis content
"""

import re
from typing import List, Dict, Tuple
from enum import Enum

class QuestionType(Enum):
    METHODOLOGY = "methodology"
    VALIDATION = "validation"
    COMPARISON = "comparison"
    THEORETICAL = "theoretical"
    PRACTICAL = "practical"
    LIMITATION = "limitation"
    FUTURE_WORK = "future_work"
    ETHICAL = "ethical"

class QuestionGenerator:
    def __init__(self):
        """Initialize the question generator."""
        self.question_templates = self._load_question_templates()
        self.technical_keywords = self._load_technical_keywords()
    
    def _load_question_templates(self) -> Dict[QuestionType, List[str]]:
        """Load question templates by category."""
        return {
            QuestionType.METHODOLOGY: [
                "Can you walk us through the mathematical derivation of [specific equation/method]?",
                "Why did you choose [specific method/approach] over [alternative method]?",
                "How do you validate the assumptions made in [specific assumption]?",
                "What are the limitations of [specific method/approach]?",
                "How would you modify your approach if [constraint/condition] changed?",
                "What is the computational complexity of your method?",
                "How do you ensure the convergence of your algorithm?",
                "What are the stability guarantees of your proposed method?"
            ],
            QuestionType.VALIDATION: [
                "How do you ensure the statistical significance of your results?",
                "What steps did you take to avoid overfitting in your model?",
                "How do you validate the accuracy of your simulation results?",
                "What is your sample size and how did you determine it?",
                "How do you account for measurement uncertainty in your results?",
                "What are the confidence intervals for your key results?",
                "How do you ensure reproducibility of your experiments?",
                "What steps did you take to minimize experimental bias?"
            ],
            QuestionType.COMPARISON: [
                "How does your approach compare to [competitor method]?",
                "What are the key differences between your method and [existing method]?",
                "How do your results compare to the state-of-the-art?",
                "What advantages does your method have over existing approaches?",
                "How do you measure improvement over baseline methods?",
                "What are the trade-offs of your approach versus [alternative]?"
            ],
            QuestionType.THEORETICAL: [
                "What are the theoretical foundations of your approach?",
                "How do you prove the optimality of your solution?",
                "What are the convergence properties of your algorithm?",
                "Can you provide a formal proof of [specific claim]?",
                "What are the necessary and sufficient conditions for [property]?",
                "How do you handle the non-convexity of your optimization problem?",
                "What is the theoretical bound on [performance metric]?"
            ],
            QuestionType.PRACTICAL: [
                "How would you implement your method in a real-world system?",
                "What are the computational requirements for practical deployment?",
                "How do you handle real-time constraints in your implementation?",
                "What are the manufacturing considerations for your design?",
                "How would you scale your approach to [larger/smaller] systems?",
                "What are the economic implications of your method?",
                "How do you ensure safety in practical applications?"
            ],
            QuestionType.LIMITATION: [
                "What are the main limitations of your work?",
                "Under what conditions would your method fail?",
                "What assumptions limit the applicability of your approach?",
                "How do you plan to address the limitations you identified?",
                "What are the boundary conditions for your method?",
                "What scenarios are outside the scope of your work?"
            ],
            QuestionType.FUTURE_WORK: [
                "What are the most promising directions for future work?",
                "How would you extend your method to [different application]?",
                "What additional validation would strengthen your work?",
                "What are the next steps for commercialization?",
                "How could your work be applied to [related problem]?"
            ],
            QuestionType.ETHICAL: [
                "What are the societal implications of your research?",
                "How do you address privacy concerns in your work?",
                "What are the environmental impacts of your technology?",
                "How do you ensure fairness in your algorithm?",
                "What are the potential misuse scenarios for your technology?"
            ]
        }
    
    def _load_technical_keywords(self) -> List[str]:
        """Load common technical keywords for context-aware question generation."""
        return [
            # Mathematics
            'algorithm', 'optimization', 'convex', 'non-convex', 'linear', 'non-linear',
            'stochastic', 'deterministic', 'probabilistic', 'statistical', 'bayesian',
            'frequentist', 'regression', 'classification', 'clustering', 'dimensionality',
            'eigenvalue', 'eigenvector', 'singular', 'gradient', 'hessian', 'jacobian',
            'convolution', 'correlation', 'fourier', 'laplace', 'z-transform',
            
            # Electrical Engineering
            'circuit', 'voltage', 'current', 'power', 'impedance', 'admittance',
            'resistance', 'capacitance', 'inductance', 'frequency', 'phase', 'gain',
            'bandwidth', 'filter', 'amplifier', 'oscillator', 'modulator', 'demodulator',
            'converter', 'inverter', 'rectifier', 'transformer', 'antenna', 'transmission',
            'impedance', 'matching', 'reflection', 'radiation', 'propagation', 'attenuation',
            'semiconductor', 'transistor', 'diode', 'mosfet', 'bjt', 'cmos', 'layout',
            'parasitic', 'interconnect', 'crosstalk', 'thermal', 'cooling', 'packaging',
            'reliability', 'aging', 'manufacturing', 'yield', 'testing', 'calibration',
            'characterization', 'noise', 'distortion', 'linearity', 'efficiency', 'loss',
            
            # Control Systems
            'feedback', 'stability', 'robustness', 'controllability', 'observability',
            'pole', 'zero', 'bode', 'nyquist', 'root', 'locus', 'pid', 'controller',
            'observer', 'estimator', 'kalman', 'adaptive', 'nonlinear', 'time-varying',
            'state-space', 'transfer', 'function', 'response', 'step', 'impulse',
            'frequency', 'domain', 'time', 'domain', 'discrete', 'continuous',
            
            # Power Systems
            'grid', 'generation', 'transmission', 'distribution', 'load', 'demand',
            'frequency', 'regulation', 'voltage', 'stability', 'transient', 'fault',
            'short-circuit', 'protection', 'relay', 'breaker', 'islanding', 'synchronization',
            'power-flow', 'load-flow', '潮流', 'optimal', 'dispatch', 'economic', 'emission',
            'renewable', 'solar', 'wind', 'storage', 'battery', 'inverter', 'converter',
            
            # Communications
            'modulation', 'demodulation', 'coding', 'decoding', 'channel', 'capacity',
            'bandwidth', 'throughput', 'latency', 'reliability', 'error', 'correction',
            'multiplexing', 'multiple', 'access', 'protocol', 'network', 'internet',
            'wireless', 'cellular', 'mimo', 'ofdm', 'spread', 'spectrum', 'interference',
            
            # Computer Engineering
            'architecture', 'processor', 'memory', 'cache', 'pipeline', 'parallel',
            'distributed', 'embedded', 'real-time', 'operating', 'system', 'compiler',
            'assembly', 'instruction', 'execution', 'optimization', 'verification',
            'fpga', 'asic', 'vhdl', 'verilog', 'synthesis', 'place', 'route',
            'timing', 'constraint', 'power', 'consumption', 'thermal', 'management',
            
            # AI/ML
            'neural', 'network', 'deep', 'learning', 'machine', 'training', 'testing',
            'validation', 'supervised', 'unsupervised', 'reinforcement', 'feature',
            'extraction', 'selection', 'dimensionality', 'reduction', 'overfitting',
            'underfitting', 'bias', 'variance', 'tradeoff', 'hyperparameter', 'tuning',
            'gradient', 'descent', 'backpropagation', 'activation', 'function', 'loss',
            'accuracy', 'precision', 'recall', 'f1', 'auc', 'roc', 'confusion', 'matrix'
        ]
    
    def generate_questions(self, thesis_content: str, num_questions: int = 20) -> List[Dict[str, str]]:
        """Generate questions based on thesis content."""
        questions = []
        
        # Identify technical areas in the content
        technical_areas = self._identify_technical_areas(thesis_content)
        
        # Generate questions for each category
        for qtype in QuestionType:
            templates = self.question_templates[qtype]
            for template in templates:
                if len(questions) >= num_questions:
                    break
                    
                # Replace placeholders with actual technical terms from the thesis
                question = self._customize_question(template, thesis_content, technical_areas)
                
                questions.append({
                    'question': question,
                    'category': qtype.value,
                    'difficulty': self._estimate_difficulty(question)
                })
        
        # Sort by estimated difficulty and return requested number
        questions.sort(key=lambda x: x['difficulty'], reverse=True)
        return questions[:num_questions]
    
    def _identify_technical_areas(self, content: str) -> List[str]:
        """Identify technical areas in the content."""
        content_lower = content.lower()
        found_areas = []
        
        for keyword in self.technical_keywords:
            if keyword in content_lower:
                found_areas.append(keyword)
        
        return list(set(found_areas))
    
    def _customize_question(self, template: str, content: str, technical_areas: List[str]) -> str:
        """Customize a question template with specific technical terms."""
        customized = template
        
        # Replace generic placeholders with specific terms from the thesis
        if '[specific' in template.lower():
            # Find a relevant technical term to insert
            if technical_areas:
                # Choose a technical term that appears in the content
                for term in technical_areas[:3]:  # Use first 3 terms
                    if '[specific equation/method]' in customized.lower():
                        customized = customized.replace('[specific equation/method]', f"the {term} equation/method")
                    elif '[specific method/approach]' in customized.lower():
                        customized = customized.replace('[specific method/approach]', f"the {term} method/approach")
                    elif '[specific assumption]' in customized.lower():
                        customized = customized.replace('[specific assumption]', f"the {term} assumption")
                    elif '[specific method]' in customized.lower():
                        customized = customized.replace('[specific method]', f"the {term} method")
                    elif '[alternative method]' in customized.lower():
                        customized = customized.replace('[alternative method]', f"an alternative {term} method")
                    elif '[constraint/condition]' in customized.lower():
                        customized = customized.replace('[constraint/condition]', f"the {term} constraint/condition")
                    elif '[specific claim]' in customized.lower():
                        customized = customized.replace('[specific claim]', f"the claim about {term}")
                    elif '[performance metric]' in customized.lower():
                        customized = customized.replace('[performance metric]', f"the {term} metric")
                    elif '[different application]' in customized.lower():
                        customized = customized.replace('[different application]', f"a different {term} application")
                    elif '[related problem]' in customized.lower():
                        customized = customized.replace('[related problem]', f"a related {term} problem")
                    elif '[competitor method]' in customized.lower():
                        customized = customized.replace('[competitor method]', f"a competing {term} method")
                    elif '[existing method]' in customized.lower():
                        customized = customized.replace('[existing method]', f"an existing {term} method")
                    elif '[alternative]' in customized.lower():
                        customized = customized.replace('[alternative]', f"an alternative {term} approach")
                    elif '[larger/smaller] systems' in customized.lower():
                        customized = customized.replace('[larger/smaller] systems', f"larger/smaller {term} systems")
                    elif '[property]' in customized.lower():
                        customized = customized.replace('[property]', f"the {term} property")
        
        # Replace other generic placeholders
        if '[existing method]' in customized:
            customized = customized.replace('[existing method]', 'existing approaches')
        if '[competitor method]' in customized:
            customized = customized.replace('[competitor method]', 'competing methods')
        if '[alternative]' in customized:
            customized = customized.replace('[alternative]', 'alternative approaches')
        if '[larger/smaller] systems' in customized:
            customized = customized.replace('[larger/smaller] systems', 'larger or smaller systems')
        if '[related problem]' in customized:
            customized = customized.replace('[related problem]', 'related problems')
        if '[different application]' in customized:
            customized = customized.replace('[different application]', 'different applications')
        
        return customized
    
    def _estimate_difficulty(self, question: str) -> int:
        """Estimate the difficulty of a question based on keywords."""
        difficulty = 5  # Base difficulty
        
        # Increase difficulty for complex concepts
        if any(word in question.lower() for word in ['prove', 'derive', 'formal', 'theoretical', 'convergence', 'stability', 'optimality']):
            difficulty += 3
        if any(word in question.lower() for word in ['mathematical', 'algorithm', 'complexity', 'bound', 'guarantee', 'proof']):
            difficulty += 2
        if any(word in question.lower() for word in ['limitations', 'assumptions', 'conditions', 'boundary']):
            difficulty += 1
        if any(word in question.lower() for word in ['practical', 'implementation', 'real-world', 'scale', 'manufacturing']):
            difficulty += 1
        
        # Cap at 10
        return min(difficulty, 10)
    
    def generate_targeted_questions(self, thesis_content: str, focus_areas: List[str], num_questions: int = 10) -> List[Dict[str, str]]:
        """Generate questions focused on specific areas of the thesis."""
        targeted_questions = []
        
        for area in focus_areas:
            # Generate questions specifically about this area
            area_questions = []
            
            # Add methodology questions about this area
            for template in self.question_templates[QuestionType.METHODOLOGY]:
                if area.lower() in template.lower() or any(kw in area.lower() for kw in self.technical_keywords):
                    question = template.replace('[specific method/approach]', f"the {area} approach")
                    question = question.replace('[specific equation/method]', f"the {area} method")
                    area_questions.append({
                        'question': question,
                        'category': 'methodology',
                        'focus_area': area,
                        'difficulty': self._estimate_difficulty(question)
                    })
            
            # Add validation questions about this area
            for template in self.question_templates[QuestionType.VALIDATION]:
                question = template.replace('[specific method/approach]', f"the {area} approach")
                area_questions.append({
                    'question': question,
                    'category': 'validation',
                    'focus_area': area,
                    'difficulty': self._estimate_difficulty(question)
                })
            
            # Add comparison questions about this area
            for template in self.question_templates[QuestionType.COMPARISON]:
                question = template.replace('[existing method]', f"existing {area} methods")
                area_questions.append({
                    'question': question,
                    'category': 'comparison',
                    'focus_area': area,
                    'difficulty': self._estimate_difficulty(question)
                })
            
            # Add to main list
            targeted_questions.extend(area_questions)
        
        # Return requested number, sorted by difficulty
        targeted_questions.sort(key=lambda x: x['difficulty'], reverse=True)
        return targeted_questions[:num_questions]
    
    def generate_reviewer_2_questions(self, thesis_content: str) -> List[Dict[str, str]]:
        """Generate particularly challenging 'Reviewer 2' style questions."""
        reviewer_2_templates = [
            "This work seems to reinvent the wheel. How is this significantly different from [specific prior work]?",
            "The sample size is too small to draw meaningful conclusions. How do you justify this?",
            "The authors fail to address the fundamental limitation of [specific limitation]. How do you respond?",
            "The experimental setup has serious flaws that invalidate the results. Specifically, [specific flaw].",
            "The mathematical derivations are incomplete and lack rigor. Can you provide complete proofs?",
            "The literature review is inadequate and misses key related work such as [specific work].",
            "The claimed improvements are marginal at best. How do you justify the added complexity?",
            "The scalability of this approach is questionable. How would it work with [larger dataset/problem]?",
            "The reproducibility of these results is unclear. What steps were taken to ensure reproducibility?",
            "The theoretical analysis is superficial. How do you prove the claimed properties?",
            "The evaluation is insufficient and lacks proper baselines. Why weren't [specific baseline] methods compared?",
            "The assumptions made are unrealistic for practical applications. How do you address this?",
            "The statistical analysis is flawed. How do you account for [specific statistical issue]?",
            "The computational complexity makes this impractical for real-world use. How do you respond?",
            "The authors misunderstand the fundamental problem. The real challenge is [specific challenge]."
        ]
        
        reviewer_2_questions = []
        
        for template in reviewer_2_templates:
            # Customize with specific terms from the thesis
            question = template
            technical_areas = self._identify_technical_areas(thesis_content)
            
            # Replace placeholders with thesis-specific terms
            if '[specific prior work]' in question and technical_areas:
                question = question.replace('[specific prior work]', f"prior work on {technical_areas[0]}")
            if '[specific limitation]' in question and technical_areas:
                question = question.replace('[specific limitation]', f"the {technical_areas[0]} limitation")
            if '[specific flaw]' in question and technical_areas:
                question = question.replace('[specific flaw]', f"issues with the {technical_areas[0]} setup")
            if '[larger dataset/problem]' in question and technical_areas:
                question = question.replace('[larger dataset/problem]', f"larger {technical_areas[0]} problems")
            if '[specific work]' in question and technical_areas:
                question = question.replace('[specific work]', f"key {technical_areas[0]} research")
            if '[specific baseline]' in question and technical_areas:
                question = question.replace('[specific baseline]', f"standard {technical_areas[0]} methods")
            if '[specific challenge]' in question and technical_areas:
                question = question.replace('[specific challenge]', f"the {technical_areas[0]} challenge")
            if '[specific statistical issue]' in question and technical_areas:
                question = question.replace('[specific statistical issue]', f"{technical_areas[0]} statistical issues")
            
            reviewer_2_questions.append({
                'question': question,
                'category': 'reviewer_2',
                'difficulty': 8,  # Very difficult
                'style': 'critical'
            })
        
        return reviewer_2_questions

def main():
    """Example usage of the Question Generator."""
    print("ELECTRICIAN - Defense Simulation Orchestrator")
    print("Question Generator Tool\n")
    
    generator = QuestionGenerator()
    
    # Sample thesis content for demonstration
    sample_content = """
    This thesis presents a novel approach to wide-bandgap semiconductor reliability.
    We propose a new physics-based lifetime prediction model for GaN-on-Si devices.
    The mathematical model is based on the Arrhenius equation and incorporates
    thermal cycling effects. We conducted extensive testing on 50 samples over
    1000 hours to validate our theoretical predictions.
    
    Our method improves upon existing empirical models by considering the physical
    mechanisms of degradation. The model accounts for gate oxide degradation,
    hot carrier injection, and time-dependent dielectric breakdown.
    
    The experimental setup includes temperature cycling from -40°C to 150°C
    with dwell times of 30 minutes. We measured drain current, gate leakage,
    and threshold voltage shifts as degradation indicators.
    """
    
    print("Generating general defense questions...")
    general_questions = generator.generate_questions(sample_content, 10)
    
    for i, q in enumerate(general_questions, 1):
        print(f"{i}. [{q['category']}] {q['question']}")
        print()
    
    print("\n" + "="*60 + "\n")
    
    print("Generating 'Reviewer 2' style questions...")
    reviewer_2_questions = generator.generate_reviewer_2_questions(sample_content)
    
    for i, q in enumerate(reviewer_2_questions[:5], 1):  # Show first 5
        print(f"{i}. {q['question']}")
        print()

if __name__ == "__main__":
    main()