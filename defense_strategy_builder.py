#!/usr/bin/env python3
"""
Defense Strategy Builder
Creates comprehensive defense preparation strategies based on thesis analysis and committee profiling
"""

from typing import Dict, List, Tuple
from thesis_analyzer import ThesisAnalyzer
from committee_profiler import CommitteeProfiler
from thesis_weakness_detector import ThesisWeaknessDetector
from question_generator import QuestionGenerator

class DefenseStrategyBuilder:
    def __init__(self):
        """Initialize the defense strategy builder."""
        self.analyzer = ThesisAnalyzer()
        self.profiler = CommitteeProfiler()
        self.detector = ThesisWeaknessDetector(self.analyzer)
        self.generator = QuestionGenerator()
        
        self.strategies = {}
    
    def build_comprehensive_strategy(self) -> Dict[str, any]:
        """Build a comprehensive defense strategy."""
        strategy = {
            'timeline': self._create_preparation_timeline(),
            'content_focus_areas': self._identify_content_focus_areas(),
            'committee_specific_prep': self._create_committee_specific_strategies(),
            'weakness_mitigation': self._create_weakness_mitigation_plan(),
            'question_preparation': self._prepare_for_questions(),
            'backup_materials': self._prepare_backup_materials(),
            'day_of_defense_tips': self._create_day_of_tips(),
            'stress_management': self._create_stress_management_plan()
        }
        
        return strategy
    
    def _create_preparation_timeline(self) -> Dict[str, List[str]]:
        """Create a preparation timeline."""
        return {
            '8_weeks_before': [
                "Complete thesis analysis and weakness detection",
                "Profile committee members and their expertise",
                "Begin intensive review of technical content",
                "Start practicing presentations"
            ],
            '6_weeks_before': [
                "Address identified weaknesses in thesis",
                "Develop detailed responses for technical questions",
                "Create comprehensive backup slides",
                "Schedule first mock defense"
            ],
            '4_weeks_before': [
                "Continue mock defenses with peers",
                "Refine responses based on feedback",
                "Prepare for committee-specific questions",
                "Review all derivations and proofs"
            ],
            '2_weeks_before': [
                "Final mock defenses",
                "Polish presentation and timing",
                "Prepare mental and physical readiness",
                "Final review of all materials"
            ],
            '1_week_before': [
                "Light review only",
                "Prepare defense day logistics",
                "Rest and mental preparation",
                "Final equipment checks"
            ],
            'day_of': [
                "Arrive early and prepared",
                "Stay calm and confident",
                "Listen carefully to questions",
                "Take time to think before answering"
            ]
        }
    
    def _identify_content_focus_areas(self) -> List[Dict[str, any]]:
        """Identify key content areas to focus on."""
        # Analyze thesis complexity
        complexity = self.analyzer.analyze_complexity()
        
        # Identify most complex areas
        sorted_complexity = sorted(complexity.items(), key=lambda x: x[1], reverse=True)
        
        focus_areas = []
        for area, score in sorted_complexity[:5]:  # Top 5 complex areas
            if score > 0:  # Only include areas with substantial complexity
                focus_areas.append({
                    'area': area,
                    'complexity_score': score,
                    'recommended_study_hours': min(score * 2, 20),  # Cap at 20 hours
                    'materials_to_review': self._get_materials_for_area(area)
                })
        
        return focus_areas
    
    def _get_materials_for_area(self, area: str) -> List[str]:
        """Get relevant materials for a specific area."""
        materials = []
        
        # Add equations related to the area
        for eq in self.analyzer.equations:
            if area.lower() in eq.lower():
                materials.append(f"Equation: {eq}")
        
        # Add figures related to the area
        for fig in self.analyzer.figures:
            if area.lower() in fig.lower():
                materials.append(f"Figure: {fig}")
        
        # Add chapters related to the area
        for chap, content in self.analyzer.chapters.items():
            if area.lower() in content.lower():
                materials.append(f"Chapter: {chap}")
        
        return materials[:5]  # Limit to 5 materials
    
    def _create_committee_specific_strategies(self) -> List[Dict[str, any]]:
        """Create strategies specific to each committee member."""
        strategies = []
        
        for member in self.profiler.members:
            # Identify overlap between member expertise and thesis topics
            overlapping_topics = []
            for thesis_topic in self.analyzer.key_technical_areas:
                if any(expertise.lower() in thesis_topic.lower() for expertise in member.expertise):
                    overlapping_topics.append(thesis_topic)
            
            strategy = {
                'member_name': member.name,
                'expertise_overlap': overlapping_topics,
                'questioning_style': member.questioning_style,
                'known_criticisms': member.known_criticisms,
                'preparation_focus': [
                    f"Review {member.name}'s recent publications on {member.research_focus}",
                    f"Prepare responses to their known criticisms: {', '.join(member.known_criticisms[:2])}",
                    f"Anticipate {member.questioning_style} questions about {', '.join(member.expertise[:2])}",
                    f"Prepare backup slides for {', '.join(member.potential_concerns)}"
                ]
            }
            
            strategies.append(strategy)
        
        return strategies
    
    def _create_weakness_mitigation_plan(self) -> Dict[str, List[str]]:
        """Create a plan to mitigate identified weaknesses."""
        weaknesses = self.detector.detect_weaknesses()
        
        mitigation_plan = {}
        
        for category, items in weaknesses.items():
            if items:
                mitigation_plan[category] = [
                    f"Address {len(items)} potential {category} weaknesses",
                    "Prepare detailed explanations for each identified issue",
                    "Develop contingency responses for related questions",
                    "Consider adding clarifications to presentation if appropriate"
                ]
        
        # Add general mitigation strategies
        mitigation_plan['general'] = [
            "Practice explaining complex concepts in simple terms",
            "Prepare to acknowledge limitations honestly but confidently",
            "Develop clear explanations of why certain approaches were chosen",
            "Be ready to discuss future work and improvements"
        ]
        
        return mitigation_plan
    
    def _prepare_for_questions(self) -> Dict[str, List[str]]:
        """Prepare for different types of questions."""
        question_types = {
            'technical_depth': [
                "Be ready to derive key equations on the spot",
                "Practice explaining your methodology step-by-step",
                "Prepare to defend your approach against alternatives",
                "Know the mathematical foundations of your work"
            ],
            'validation': [
                "Explain your experimental design and methodology",
                "Justify sample sizes and testing conditions",
                "Discuss limitations of your validation approach",
                "Be prepared to suggest additional validation"
            ],
            'comparison': [
                "Know the state-of-the-art in your field",
                "Understand pros and cons of competing approaches",
                "Be able to articulate your contributions clearly",
                "Prepare to discuss when your approach is advantageous"
            ],
            'future_work': [
                "Have concrete ideas for next steps",
                "Understand the broader impact of your work",
                "Be able to discuss applications and extensions",
                "Know the research roadmap in your area"
            ],
            'limitations': [
                "Acknowledge limitations honestly",
                "Explain why certain limitations exist",
                "Discuss how limitations might be addressed",
                "Frame limitations as opportunities for future work"
            ]
        }
        
        return question_types
    
    def _prepare_backup_materials(self) -> List[str]:
        """Prepare backup materials for the defense."""
        backup_materials = [
            "Detailed derivations of all key equations",
            "Additional experimental results not in main presentation",
            "Extended literature review with more references",
            "Alternative approaches that were considered",
            "Sensitivity analyses and parameter studies",
            "Implementation details and code snippets",
            "Additional figures and tables",
            "Responses to potential reviewer criticisms",
            "Timeline of research progress",
            "Collaboration and contribution statements"
        ]
        
        return backup_materials
    
    def _create_day_of_tips(self) -> List[str]:
        """Create tips for the day of the defense."""
        return [
            "Arrive early and test all equipment",
            "Bring multiple copies of your thesis",
            "Have backup slides ready",
            "Prepare a clear, concise summary of your work",
            "Listen carefully to each question before answering",
            "Take a moment to think before responding",
            "Ask for clarification if a question is unclear",
            "Stay calm and confident, even with difficult questions",
            "Remember that committee wants you to succeed",
            "Focus on demonstrating your expertise and knowledge",
            "Keep answers concise but complete",
            "Thank committee members for their questions and feedback"
        ]
    
    def _create_stress_management_plan(self) -> List[str]:
        """Create a stress management plan."""
        return [
            "Practice deep breathing exercises",
            "Visualize successful defense scenarios",
            "Maintain regular exercise routine",
            "Get adequate sleep in the week leading up to defense",
            "Eat well and stay hydrated",
            "Practice mindfulness or meditation",
            "Talk to friends, family, or mentors for support",
            "Remember that nervousness is normal and expected",
            "Focus on your accomplishments and expertise",
            "Prepare for the defense, then trust your preparation"
        ]
    
    def generate_strategy_document(self) -> str:
        """Generate a complete strategy document."""
        strategy = self.build_comprehensive_strategy()
        
        doc = []
        doc.append("COMPREHENSIVE DEFENSE PREPARATION STRATEGY")
        doc.append("=" * 60)
        doc.append("")
        
        # Timeline
        doc.append("DEFENSE PREPARATION TIMELINE:")
        doc.append("-" * 30)
        for period, tasks in strategy['timeline'].items():
            doc.append(f"\n{period.upper()}:")
            for task in tasks:
                doc.append(f"  • {task}")
        doc.append("")
        
        # Content Focus Areas
        doc.append("CONTENT FOCUS AREAS:")
        doc.append("-" * 20)
        for area in strategy['content_focus_areas']:
            doc.append(f"\n{area['area'].replace('_', ' ').title()}:")
            doc.append(f"  Complexity Score: {area['complexity_score']}")
            doc.append(f"  Recommended Study Hours: {area['recommended_study_hours']}")
            if area['materials_to_review']:
                doc.append("  Key Materials to Review:")
                for mat in area['materials_to_review']:
                    doc.append(f"    - {mat}")
        doc.append("")
        
        # Committee-Specific Strategies
        doc.append("COMMITTEE-SPECIFIC PREPARATION:")
        doc.append("-" * 35)
        for strat in strategy['committee_specific_prep']:
            doc.append(f"\n{strat['member_name']}:")
            doc.append(f"  Expertise Overlap: {', '.join(strat['expertise_overlap'])}")
            doc.append(f"  Questioning Style: {strat['questioning_style']}")
            doc.append("  Preparation Focus:")
            for focus in strat['preparation_focus']:
                doc.append(f"    - {focus}")
        doc.append("")
        
        # Weakness Mitigation
        doc.append("WEAKNESS MITIGATION PLAN:")
        doc.append("-" * 25)
        for category, plans in strategy['weakness_mitigation'].items():
            doc.append(f"\n{category.upper()}:")
            for plan in plans:
                doc.append(f"  • {plan}")
        doc.append("")
        
        # Question Preparation
        doc.append("QUESTION PREPARATION:")
        doc.append("-" * 20)
        for qtype, tips in strategy['question_preparation'].items():
            doc.append(f"\n{qtype.upper().replace('_', ' ')}:")
            for tip in tips:
                doc.append(f"  • {tip}")
        doc.append("")
        
        # Backup Materials
        doc.append("BACKUP MATERIALS TO PREPARE:")
        doc.append("-" * 30)
        for material in strategy['backup_materials']:
            doc.append(f"  • {material}")
        doc.append("")
        
        # Day-of Tips
        doc.append("DAY-OF-DEFENSE TIPS:")
        doc.append("-" * 22)
        for tip in strategy['day_of_defense_tips']:
            doc.append(f"  • {tip}")
        doc.append("")
        
        # Stress Management
        doc.append("STRESS MANAGEMENT PLAN:")
        doc.append("-" * 24)
        for plan in strategy['stress_management']:
            doc.append(f"  • {plan}")
        doc.append("")
        
        return "\n".join(doc)

def main():
    """Example usage of the Defense Strategy Builder."""
    print("ELECTRICIAN - Defense Simulation Orchestrator")
    print("Defense Strategy Builder Tool\n")
    
    builder = DefenseStrategyBuilder()
    
    # Sample thesis content for demo
    sample_content = r"""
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
    
    # Set up analyzer with sample content
    builder.analyzer.content = sample_content
    builder.analyzer.identify_technical_areas()
    builder.analyzer.extract_equations()
    builder.analyzer.extract_figures()
    
    # Add committee members for demo
    profiler = CommitteeProfiler()
    builder.profiler.add_committee_member(profiler.known_experts["Dr. Jane Smith"])
    builder.profiler.add_committee_member(profiler.known_experts["Prof. John Doe"])
    
    # Generate comprehensive strategy
    strategy_doc = builder.generate_strategy_document()
    print(strategy_doc)

if __name__ == "__main__":
    main()