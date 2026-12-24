class CourseAdvisoryExpertSystem:
    def __init__(self):
        
        self.knowledge_base = [
            {
                "code": "CS401",
                "name": "Artificial Intelligence & Machine Learning",
                "interests": {"ai", "data", "automation", "research"},
                "skills": {"python", "math", "statistics"},
                "description": "Covers neural networks, search algorithms, and predictive modeling."
            },
            {
                "code": "CS402",
                "name": "Cybersecurity & Ethical Hacking",
                "interests": {"security", "hacking", "privacy", "networking"},
                "skills": {"networking", "linux", "programming"},
                "description": "Explores cryptography, vulnerability testing, and network defense."
            },
            {
                "code": "CS403",
                "name": "Full-Stack Web Development",
                "interests": {"web", "design", "software", "startups"},
                "skills": {"html", "css", "javascript", "programming"},
                "description": "Focuses on building modern, responsive front-end and back-end web apps."
            },
            {
                "code": "CS404",
                "name": "Data Science & Big Data Analytics",
                "interests": {"data", "business", "analytics", "research"},
                "skills": {"python", "sql", "statistics", "math"},
                "description": "Teaches data wrangling, visualization, and large-scale data processing."
            },
            {
                "code": "CS405",
                "name": "Cloud Computing & DevOps",
                "interests": {"cloud", "infrastructure", "automation", "scalability"},
                "skills": {"linux", "networking", "programming"},
                "description": "Covers containerization (Docker/Kubernetes), CI/CD, and cloud platforms."
            },
            {
                "code": "CS406",
                "name": "Game Development & Computer Graphics",
                "interests": {"gaming", "design", "3d", "animation"},
                "skills": {"c++", "math", "programming"},
                "description": "Explores game engines, 3D rendering, physics simulations, and shaders."
            },
            {
                "code": "CS407",
                "name": "Human-Computer Interaction (HCI)",
                "interests": {"design", "psychology", "web", "ux"},
                "skills": {"communication", "design", "html"},
                "description": "Focuses on user experience research, prototyping, and usability testing."
            },
            {
                "code": "CS408",
                "name": "Robotics & Embedded Systems",
                "interests": {"hardware", "automation", "ai", "iot"},
                "skills": {"c++", "python", "electronics", "math"},
                "description": "Combines sensors, microcontrollers, and control algorithms for smart devices."
            }
        ]

    
    def evaluate_courses(self, student_interests, student_skills):
        recommendations = []

        for course in self.knowledge_base:
            matched_interests = student_interests.intersection(course["interests"])
            matched_skills = student_skills.intersection(course["skills"])

            
            interest_score = (len(matched_interests) / len(course["interests"])) * 60
            skill_score = (len(matched_skills) / len(course["skills"])) * 40
            total_score = round(interest_score + skill_score, 1)

           
            if matched_interests or matched_skills:
                recommendations.append({
                    "course": course,
                    "score": total_score,
                    "matched_interests": matched_interests,
                    "matched_skills": matched_skills,
                    "missing_skills": course["skills"] - student_skills
                })

       
        recommendations.sort(key=lambda x: x["score"], reverse=True)
        return recommendations

    def get_available_options(self):
        all_interests = sorted({i for c in self.knowledge_base for i in c["interests"]})
        all_skills = sorted({s for c in self.knowledge_base for s in c["skills"]})
        return all_interests, all_skills

    
    def run(self):
        print("=" * 60)
        print("   UNIVERSITY COURSE ADVISORY EXPERT SYSTEM")
        print("=" * 60)

        all_interests, all_skills = self.get_available_options()

        print("\nAvailable Interests:")
        print(", ".join(all_interests))
        raw_interests = input("\nEnter your interests (comma-separated): ")
        student_interests = {i.strip().lower() for i in raw_interests.split(",") if i.strip()}

        print("\nAvailable Skills:")
        print(", ".join(all_skills))
        raw_skills = input("\nEnter your current skills (comma-separated): ")
        student_skills = {s.strip().lower() for s in raw_skills.split(",") if s.strip()}

        print("\n" + "=" * 60)
        print("   ANALYZING YOUR PROFILE...")
        print("=" * 60)

        results = self.evaluate_courses(student_interests, student_skills)

        if not results:
            print("\nNo strong matches found based on your input. Try broadening your interests/skills.")
            return

        print(f"\nTop Elective Recommendations for You:\n")
        for rank, item in enumerate(results[:5], start=1):
            course = item["course"]
            print(f"{rank}. [{course['code']}] {course['name']} — Match: {item['score']}%")
            print(f"   Description: {course['description']}")
            
            # Explanation Facility
            if item["matched_interests"]:
                print(f"   ✓ Matches Interests: {', '.join(item['matched_interests'])}")
            if item["matched_skills"]:
                print(f"   ✓ Uses Your Skills:  {', '.join(item['matched_skills'])}")
            if item["missing_skills"]:
                print(f"   ! Skills to Build:   {', '.join(item['missing_skills'])}")
            print("-" * 60)


if __name__ == "__main__":
    expert_system = CourseAdvisoryExpertSystem()
    expert_system.run()