#!/usr/bin/env python3
"""
Mock Defense Tool
Interactive tool for conducting mock defenses with realistic committee interactions
"""

import random
import time
from typing import Dict, List, Tuple
from defense_simulator import DefenseSimulator
from question_generator import QuestionGenerator

class MockDefense:
    def __init__(self, simulator: DefenseSimulator):
        """Initialize the mock defense tool."""
        self.simulator = simulator
        self.question_generator = QuestionGenerator()
        self.is_running = False
        self.current_question = None
        self.score = 0
        self.questions_asked = 0
    
    def start_mock_defense(self, num_questions: int = 10):
        """Start an interactive mock defense session."""
        print("="*60)
        print("ELECTRICIAN - MOCK DEFENSE SIMULATOR")
        print("="*60)
        print(f"Starting mock defense with {num_questions} questions...")
        print("The committee will ask questions about your thesis.")
        print("Type your response when prompted, or 'quit' to exit.\n")
        
        self.is_running = True
        self.score = 0
        self.questions_asked = 0
        
        # Generate questions based on thesis content
        questions = self.question_generator.generate_questions(
            self.simulator.thesis_analyzer.content,
            num_questions=num_questions
        )
        
        for i in range(min(num_questions, len(questions))):
            if not self.is_running:
                break
                
            question = questions[i]['question']
            category = questions[i]['category']
            
            print(f"\n{'='*50}")
            print(f"QUESTION {i+1}/{num_questions} - CATEGORY: {category.upper()}")
            print('='*50)
            print(f"\nCommittee Member: {question}")
            
            # Simulate thinking time
            print("\nPreparing your response... (type your answer below)")
            response = input("> ")
            
            if response.lower() == 'quit':
                print("Ending mock defense early.")
                break
            
            # Evaluate response (simple heuristic for demo)
            evaluation = self._evaluate_response(response, question)
            self.score += evaluation['points']
            self.questions_asked += 1
            
            print(f"\nEvaluation: {evaluation['feedback']}")
            print(f"Points earned: {evaluation['points']}")
            print(f"Running Score: {self.score}/{self.questions_asked * 4}")
        
        self._show_final_results()
    
    def _evaluate_response(self, response: str, question: str) -> Dict[str, any]:
        """Evaluate the quality of a response."""
        points = 0
        feedback = ""
        
        # Simple heuristics for evaluation
        response_lower = response.lower()
        
        # Check for technical terms related to the question
        question_lower = question.lower()
        technical_terms = [
            'equation', 'method', 'approach', 'model', 'simulation', 
            'experiment', 'validation', 'accuracy', 'efficiency', 'performance'
        ]
        
        # Award points for technical content
        tech_points = sum(1 for term in technical_terms if term in response_lower)
        points += min(tech_points, 2)  # Max 2 points for technical content
        
        # Award points for length (indicating thoroughness)
        word_count = len(response.split())
        if word_count >= 50:
            points += 2
        elif word_count >= 20:
            points += 1
        
        # Award points for addressing the question directly
        if any(term in response_lower for term in ['because', 'since', 'therefore', 'this is because']):
            points += 1
        
        # Determine feedback based on points
        if points >= 4:
            feedback = "Excellent response! Technically sound and comprehensive."
        elif points >= 3:
            feedback = "Good response with solid technical content."
        elif points >= 2:
            feedback = "Adequate response but could include more technical detail."
        elif points >= 1:
            feedback = "Basic response, needs more technical depth."
        else:
            feedback = "Weak response, consider reviewing the technical fundamentals."
        
        return {
            'points': min(points, 4),  # Cap at 4 points per question
            'feedback': feedback,
            'word_count': word_count
        }
    
    def _show_final_results(self):
        """Display final results of the mock defense."""
        print("\n" + "="*60)
        print("MOCK DEFENSE RESULTS")
        print("="*60)
        
        if self.questions_asked > 0:
            avg_score = self.score / self.questions_asked
            percentage = (self.score / (self.questions_asked * 4)) * 100
            
            print(f"Questions Answered: {self.questions_asked}")
            print(f"Total Points Earned: {self.score}")
            print(f"Maximum Possible: {self.questions_asked * 4}")
            print(f"Average Score: {avg_score:.2f}/4.0")
            print(f"Percentage: {percentage:.1f}%")
            
            # Performance assessment
            if percentage >= 90:
                assessment = "OUTSTANDING! You're well-prepared for your defense."
            elif percentage >= 80:
                assessment = "STRONG performance. Minor improvements needed."
            elif percentage >= 70:
                assessment = "ADEQUATE preparation. Focus on weak areas."
            elif percentage >= 60:
                assessment = "NEEDS IMPROVEMENT. Significant preparation required."
            else:
                assessment = "POOR performance. Extensive review needed."
            
            print(f"\nOverall Assessment: {assessment}")
        else:
            print("No questions were answered.")
        
        print("\nRecommendations:")
        print("- Review technical fundamentals in weak areas")
        print("- Practice explaining complex concepts clearly")
        print("- Prepare for follow-up questions")
        print("- Develop concise but comprehensive answers")
        print("- Consider doing additional mock defenses")
    
    def run_committee_simulation(self):
        """Run a more realistic committee simulation."""
        print("\n" + "="*60)
        print("COMMITTEE MEMBER SIMULATION")
        print("="*60)
        
        # Simulate different committee member personalities
        committee_members = [
            {
                'name': 'Dr. Technical Expert',
                'style': 'detailed technical questions',
                'focus': ['mathematical', 'derivations', 'proofs', 'equations']
            },
            {
                'name': 'Prof. Validation Critic',
                'style': 'validation and methodology questions',
                'focus': ['validation', 'sample size', 'statistical', 'significance']
            },
            {
                'name': 'Dr. Practical Concerns',
                'style': 'practical implementation questions',
                'focus': ['implementation', 'scalability', 'real-world', 'application']
            },
            {
                'name': 'Dr. Future Directions',
                'style': 'future work and limitations',
                'focus': ['limitations', 'future', 'extensions', 'applications']
            }
        ]
        
        print("Simulating interactions with different committee member types:")
        for member in committee_members:
            print(f"- {member['name']} ({member['style']})")
        
        print("\nStarting committee simulation...")
        
        for member in committee_members:
            print(f"\n{'-'*40}")
            print(f"Committee Member: {member['name']}")
            print(f"Focus Area: {member['style']}")
            print('-'*40)
            
            # Generate questions specific to this member's focus
            focus_questions = self.question_generator.generate_targeted_questions(
                self.simulator.thesis_analyzer.content,
                member['focus'],
                num_questions=2
            )
            
            for q in focus_questions:
                print(f"\n{member['name']}: {q['question']}")
                
                # Wait for response
                response = input("Your response: ")
                
                if response.lower() == 'quit':
                    return
                
                evaluation = self._evaluate_response(response, q['question'])
                print(f"Evaluation: {evaluation['feedback']} (+{evaluation['points']} points)")

def main():
    """Example usage of the Mock Defense Tool."""
    print("ELECTRICIAN - Defense Simulation Orchestrator")
    print("Mock Defense Tool\n")
    
    # Initialize simulator with sample content
    simulator = DefenseSimulator()
    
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
    
    # Set up the simulator with sample content
    simulator.thesis_analyzer.content = sample_content
    simulator.thesis_analyzer.identify_technical_areas()
    
    # Initialize mock defense
    mock_defense = MockDefense(simulator)
    
    print("Options:")
    print("1. Standard Mock Defense")
    print("2. Committee Simulation")
    print("3. Both")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice in ['1', '3']:
        num_questions = input("How many questions for the mock defense? (default 5): ").strip()
        num_questions = int(num_questions) if num_questions.isdigit() else 5
        mock_defense.start_mock_defense(num_questions)
    
    if choice in ['2', '3']:
        print("\n" + "="*60)
        mock_defense.run_committee_simulation()

if __name__ == "__main__":
    main()