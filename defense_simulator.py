#!/usr/bin/env python3
"""
Defense Simulator - Main Orchestrator
Integrates all components for comprehensive defense preparation
"""

import json
import random
from datetime import datetime
from typing import Dict, List, Tuple
from thesis_analyzer import ThesisAnalyzer
from committee_profiler import CommitteeProfiler, CommitteeMember
from question_generator import QuestionGenerator
from derivation_helper import DerivationHelper

class DefenseSimulator:
    def __init__(self):
        """Initialize the defense simulator."""
        self.thesis_analyzer = ThesisAnalyzer()
        self.committee_profiler = CommitteeProfiler()
        self.question_generator = QuestionGenerator()
        self.derivation_helper = DerivationHelper()
        
        # Simulation state
        self.simulated_committee = []
        self.generated_questions = []
        self.defense_scenario = None
        self.performance_metrics = {}
    
    def load_thesis(self, thesis_path: str):
        """Load thesis content for analysis."""
        self.thesis_analyzer.load_thesis(thesis_path)
    
    def add_committee_member(self, member: CommitteeMember):
        """Add a committee member to the simulation."""
        self.committee_profiler.add_committee_member(member)
    
    def run_full_analysis(self):
        """Run comprehensive analysis of thesis and committee."""
        print("Running comprehensive defense analysis...")
        
        # Analyze thesis
        self.thesis_analyzer.extract_chapters()
        self.thesis_analyzer.identify_technical_areas()
        self.thesis_analyzer.extract_equations()
        self.thesis_analyzer.extract_figures()
        self.thesis_analyzer.extract_references()
        
        # Generate analysis report
        analysis_report = self.thesis_analyzer.generate_analysis_report()
        print("Thesis Analysis Complete")
        
        # Profile committee
        thesis_topics = self.thesis_analyzer.key_technical_areas
        self.defense_scenario = self.committee_profiler.create_defense_scenario(thesis_topics)
        print("Committee Profiling Complete")
        
        # Generate questions
        self.generated_questions = self.question_generator.generate_questions(
            self.thesis_analyzer.content, 
            num_questions=20
        )
        print("Question Generation Complete")
        
        print("Analysis finished!\n")
        return analysis_report
    
    def simulate_defense(self, duration_minutes: int = 60) -> Dict:
        """Simulate a complete defense session."""
        print(f"Starting defense simulation ({duration_minutes} minutes)...")
        
        simulation_results = {
            'timestamp': datetime.now().isoformat(),
            'duration_minutes': duration_minutes,
            'questions_asked': [],
            'performance_scores': {},
            'committee_feedback': [],
            'weaknesses_identified': [],
            'strengths_highlighted': []
        }
        
        # Select questions for the simulation
        selected_questions = random.sample(
            self.generated_questions, 
            min(len(self.generated_questions), duration_minutes // 3)  # Roughly 1 question per 3 minutes
        )
        
        print(f"Simulating {len(selected_questions)} questions...\n")
        
        for i, question_dict in enumerate(selected_questions):
            question = question_dict['question']
            category = question_dict['category']
            
            print(f"Question {i+1} [{category.upper()}]: {question}")
            
            # Simulate response time and quality
            response_quality = random.choice(['excellent', 'good', 'adequate', 'needs_improvement'])
            response_time_seconds = random.randint(30, 180)  # 30 sec to 3 min
            
            simulation_results['questions_asked'].append({
                'question': question,
                'category': category,
                'response_quality': response_quality,
                'response_time_seconds': response_time_seconds
            })
            
            print(f"  Response Quality: {response_quality}")
            print(f"  Response Time: {response_time_seconds}s\n")
        
        # Calculate performance metrics
        quality_scores = {
            'excellent': 4,
            'good': 3,
            'adequate': 2,
            'needs_improvement': 1
        }
        
        total_score = sum(quality_scores[q['response_quality']] for q in simulation_results['questions_asked'])
        avg_score = total_score / len(simulation_results['questions_asked']) if simulation_results['questions_asked'] else 0
        
        simulation_results['performance_scores'] = {
            'average_quality': avg_score,
            'total_questions': len(simulation_results['questions_asked']),
            'excellent_responses': sum(1 for q in simulation_results['questions_asked'] if q['response_quality'] == 'excellent'),
            'improvement_needed': sum(1 for q in simulation_results['questions_asked'] if q['response_quality'] == 'needs_improvement')
        }
        
        # Identify weaknesses based on low-scoring questions
        low_scoring = [q for q in simulation_results['questions_asked'] if q['response_quality'] in ['needs_improvement', 'adequate']]
        simulation_results['weaknesses_identified'] = [q['question'] for q in low_scoring]
        
        # Highlight strengths based on high-scoring questions
        high_scoring = [q for q in simulation_results['questions_asked'] if q['response_quality'] == 'excellent']
        simulation_results['strengths_highlighted'] = [q['question'] for q in high_scoring]
        
        return simulation_results
    
    def generate_defense_report(self, simulation_results: Dict) -> str:
        """Generate a comprehensive defense preparation report."""
        report = []
        report.append("COMPREHENSIVE DEFENSE PREPARATION REPORT")
        report.append("=" * 60)
        report.append(f"Generated: {simulation_results['timestamp']}")
        report.append(f"Simulation Duration: {simulation_results['duration_minutes']} minutes")
        report.append("")
        
        # Performance Summary
        report.append("PERFORMANCE SUMMARY:")
        report.append("-" * 20)
        perf = simulation_results['performance_scores']
        report.append(f"  Average Response Quality: {perf['average_quality']:.2f}/4.0")
        report.append(f"  Total Questions Answered: {perf['total_questions']}")
        report.append(f"  Excellent Responses: {perf['excellent_responses']}")
        report.append(f"  Need Improvement: {perf['improvement_needed']}")
        report.append("")
        
        # Committee Analysis
        report.append("COMMITTEE ANALYSIS:")
        report.append("-" * 20)
        report.append(self.defense_scenario or "No committee analysis available")
        report.append("")
        
        # Weaknesses to Address
        if simulation_results['weaknesses_identified']:
            report.append("AREAS REQUIRING IMPROVEMENT:")
            report.append("-" * 30)
            for i, weakness in enumerate(simulation_results['weaknesses_identified'][:5], 1):  # Top 5
                report.append(f"  {i}. {weakness[:100]}{'...' if len(weakness) > 100 else ''}")
            if len(simulation_results['weaknesses_identified']) > 5:
                report.append(f"  ... and {len(simulation_results['weaknesses_identified']) - 5} more")
            report.append("")
        
        # Strengths to Leverage
        if simulation_results['strengths_highlighted']:
            report.append("STRENGTHS TO EMPHASIZE:")
            report.append("-" * 25)
            for i, strength in enumerate(simulation_results['strengths_highlighted'][:5], 1):  # Top 5
                report.append(f"  {i}. {strength[:100]}{'...' if len(strength) > 100 else ''}")
            if len(simulation_results['strengths_highlighted']) > 5:
                report.append(f"  ... and {len(simulation_results['strengths_highlighted']) - 5} more")
            report.append("")
        
        # Recommended Preparation Strategies
        report.append("RECOMMENDED PREPARATION STRATEGIES:")
        report.append("-" * 35)
        
        # Based on thesis analysis
        complexity = self.thesis_analyzer.analyze_complexity()
        max_complexity_area = max(complexity, key=complexity.get)
        report.append(f"  1. Focus on {max_complexity_area.replace('_', ' ').title()} - This is your most complex area")
        
        # Based on weaknesses identified
        if simulation_results['weaknesses_identified']:
            report.append(f"  2. Prepare detailed responses for the {len(simulation_results['weaknesses_identified'])} challenging questions identified")
        
        # General recommendations
        report.append("  3. Review all equations and derivations in your thesis")
        report.append("  4. Prepare backup slides for each technical area")
        report.append("  5. Practice explaining complex concepts in simple terms")
        report.append("  6. Anticipate questions about limitations and future work")
        report.append("  7. Prepare for 'Reviewer 2' style critical questions")
        report.append("")
        
        # Practice Schedule
        report.append("PRACTICE SCHEDULE RECOMMENDATION:")
        report.append("-" * 32)
        report.append("  Week 1: Technical content mastery")
        report.append("  Week 2: Mock defenses with colleagues")
        report.append("  Week 3: Committee-specific preparation")
        report.append("  Week 4: Final review and relaxation")
        report.append("")
        
        return "\n".join(report)
    
    def generate_derivation_help(self, topics: List[str]) -> Dict[str, str]:
        """Generate specific derivations for challenging topics."""
        derivation_help = {}
        
        for topic in topics:
            derivation = self.derivation_helper.get_derivation(topic)
            if derivation:
                derivation_help[topic] = {
                    'title': derivation['title'],
                    'formula': derivation['formula'],
                    'key_steps': derivation['derivation_steps'][:3]  # First 3 steps
                }
            else:
                # Try to find similar topics
                available_derivations = self.derivation_helper.list_derivations()
                for avail_topic in available_derivations:
                    if topic.lower() in avail_topic or avail_topic in topic.lower():
                        derivation = self.derivation_helper.get_derivation(avail_topic)
                        if derivation:
                            derivation_help[topic] = {
                                'title': derivation['title'],
                                'formula': derivation['formula'],
                                'key_steps': derivation['derivation_steps'][:3]
                            }
                            break
        
        return derivation_help

def main():
    """Example usage of the Defense Simulator."""
    print("ELECTRICIAN - Defense Simulation Orchestrator")
    print("Main Defense Simulator\n")
    
    simulator = DefenseSimulator()
    
    # Since we don't have an actual thesis file, we'll simulate with sample content
    # In real usage, you would load an actual thesis:
    # simulator.load_thesis("/path/to/thesis/document")
    
    # Add committee members (in real usage, these would be actual committee members)
    # For demo, we'll use the known experts from the committee profiler
    profiler = CommitteeProfiler()
    simulator.add_committee_member(profiler.known_experts["Dr. Jane Smith"])
    simulator.add_committee_member(profiler.known_experts["Prof. John Doe"])
    
    # Simulate thesis content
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
    
    # Manually set the content for demo purposes
    simulator.thesis_analyzer.content = sample_content
    simulator.thesis_analyzer.extract_chapters()
    simulator.thesis_analyzer.identify_technical_areas()
    simulator.thesis_analyzer.extract_equations()
    
    # Run full analysis
    analysis_report = simulator.run_full_analysis()
    print(analysis_report)
    
    # Run simulation
    simulation_results = simulator.simulate_defense(duration_minutes=30)
    
    # Generate comprehensive report
    final_report = simulator.generate_defense_report(simulation_results)
    print(final_report)
    
    # Generate specific derivation help for challenging topics
    challenging_topics = ["arrhenius equation", "gauss's law", "laplace transform"]
    derivation_help = simulator.generate_derivation_help(challenging_topics)
    
    print("\nDERIVATION HELP FOR CHALLENGING TOPICS:")
    print("-" * 40)
    for topic, help_info in derivation_help.items():
        print(f"\n{topic.upper()}:")
        print(f"  Title: {help_info['title']}")
        print(f"  Formula: {help_info['formula']}")
        print("  Key Steps:")
        for step in help_info['key_steps']:
            print(f"    - {step}")

if __name__ == "__main__":
    main()