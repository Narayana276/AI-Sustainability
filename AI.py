import json
import random
from datetime import datetime, timedelta
import sys
import io

# Fix for Windows console encoding issues
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

class SmartCampusEnergyMonitor:
    
    
    def __init__(self):
        self.buildings = {
            "Main Block": {"capacity": 500, "floors": 4, "ac_units": 20, "lights": 200},
            "Library": {"capacity": 300, "floors": 3, "ac_units": 15, "lights": 150},
            "Lab Block": {"capacity": 400, "floors": 3, "ac_units": 25, "lights": 180},
            "Hostel A": {"capacity": 600, "floors": 5, "ac_units": 30, "lights": 300},
            "Cafeteria": {"capacity": 200, "floors": 1, "ac_units": 10, "lights": 80}
        }
        
        self.energy_data = {}
        self.alerts = []
        self.recommendations = []
        
    def generate_current_usage(self, building_name):
        building = self.buildings[building_name]
        
        hour = datetime.now().hour
        
        if 9 <= hour <= 17:
            occupancy_factor = random.uniform(0.6, 0.9)
        elif 18 <= hour <= 22:
            occupancy_factor = random.uniform(0.3, 0.6)
        else:
            occupancy_factor = random.uniform(0.05, 0.2)
        
        ac_consumption = building["ac_units"] * 1.5 * occupancy_factor
        light_consumption = building["lights"] * 0.06 * occupancy_factor
        equipment_consumption = building["capacity"] * 0.1 * occupancy_factor
        
        total_consumption = ac_consumption + light_consumption + equipment_consumption
        
        return {
            "building": building_name,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_kwh": round(total_consumption, 2),
            "ac_kwh": round(ac_consumption, 2),
            "lights_kwh": round(light_consumption, 2),
            "equipment_kwh": round(equipment_consumption, 2),
            "occupancy_rate": round(occupancy_factor * 100, 1),
            "efficiency_score": self.calculate_efficiency_score(total_consumption, building["capacity"], occupancy_factor)
        }
    
    def calculate_efficiency_score(self, consumption, capacity, occupancy):
        """Calculate energy efficiency score (0-100)"""
        expected_consumption = capacity * 0.15 * occupancy
        if expected_consumption == 0:
            return 100
        
        efficiency = (expected_consumption / consumption) * 100
        return min(100, max(0, round(efficiency, 1)))
    
    def predict_daily_consumption(self, building_name):
        """Predict total daily energy consumption"""
        building = self.buildings[building_name]
        
        daily_total = 0
        hourly_predictions = []
        
        for hour in range(24):
            if 9 <= hour <= 17:  
                factor = random.uniform(0.7, 0.9)
            elif 18 <= hour <= 22:  
                factor = random.uniform(0.4, 0.6)
            else:  
                factor = random.uniform(0.1, 0.2)
            
            hourly_kwh = (building["ac_units"] * 1.5 + 
                         building["lights"] * 0.06 + 
                         building["capacity"] * 0.1) * factor
            
            daily_total += hourly_kwh
            hourly_predictions.append({
                "hour": f"{hour:02d}:00",
                "predicted_kwh": round(hourly_kwh, 2)
            })
        
        return {
            "building": building_name,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "predicted_total_kwh": round(daily_total, 2),
            "estimated_cost": round(daily_total * 6.5, 2),  
            "carbon_footprint_kg": round(daily_total * 0.82, 2),  
            "hourly_breakdown": hourly_predictions[:5]  
        }
    
    def detect_anomalies(self):
        """Detect unusual energy consumption patterns"""
        anomalies = []
        
        for building_name in self.buildings.keys():
            usage = self.generate_current_usage(building_name)
            
            
            if usage["occupancy_rate"] < 20 and usage["total_kwh"] > 10:
                anomalies.append({
                    "building": building_name,
                    "type": "High consumption during low occupancy",
                    "current_kwh": usage["total_kwh"],
                    "occupancy": usage["occupancy_rate"],
                    "severity": "High",
                    "recommendation": "Check for lights/AC left on in empty areas"
                })
            
            if usage["efficiency_score"] < 60:
                anomalies.append({
                    "building": building_name,
                    "type": "Low energy efficiency",
                    "efficiency_score": usage["efficiency_score"],
                    "severity": "Medium",
                    "recommendation": "Review HVAC settings and lighting schedules"
                })
        
        return anomalies
    
    def generate_recommendations(self, building_name):
        """Generate AI-powered energy saving recommendations"""
        usage = self.generate_current_usage(building_name)
        recommendations = []
        
        if usage["ac_kwh"] > usage["total_kwh"] * 0.5:
            recommendations.append({
                "category": "HVAC Optimization",
                "suggestion": "AC consumption is high. Set temperature to 24°C and use ceiling fans.",
                "potential_savings_kwh": round(usage["ac_kwh"] * 0.2, 2),
                "savings_percentage": 20
            })
        
        if usage["lights_kwh"] > usage["total_kwh"] * 0.3:
            recommendations.append({
                "category": "Lighting Efficiency",
                "suggestion": "Install motion sensors and use LED bulbs in high-usage areas.",
                "potential_savings_kwh": round(usage["lights_kwh"] * 0.3, 2),
                "savings_percentage": 30
            })
        
        if usage["occupancy_rate"] < 50:
            recommendations.append({
                "category": "Smart Scheduling",
                "suggestion": f"Occupancy is {usage['occupancy_rate']}%. Turn off systems in unused sections.",
                "potential_savings_kwh": round(usage["total_kwh"] * 0.25, 2),
                "savings_percentage": 25
            })
        
        recommendations.append({
            "category": "Renewable Energy",
            "suggestion": "Consider solar panel installation. Your building gets 5-6 hours of peak sunlight.",
            "potential_savings_kwh": round(usage["total_kwh"] * 0.4, 2),
            "savings_percentage": 40
        })
        
        return recommendations
    
    def get_campus_overview(self):
        """Get campus-wide energy overview"""
        total_consumption = 0
        total_cost = 0
        total_carbon = 0
        building_stats = []
        
        for building_name in self.buildings.keys():
            usage = self.generate_current_usage(building_name)
            prediction = self.predict_daily_consumption(building_name)
            
            total_consumption += prediction["predicted_total_kwh"]
            total_cost += prediction["estimated_cost"]
            total_carbon += prediction["carbon_footprint_kg"]
            
            building_stats.append({
                "building": building_name,
                "current_kwh": usage["total_kwh"],
                "daily_predicted_kwh": prediction["predicted_total_kwh"],
                "efficiency_score": usage["efficiency_score"]
            })
        
        return {
            "campus_total_kwh": round(total_consumption, 2),
            "campus_total_cost_rs": round(total_cost, 2),
            "campus_carbon_kg": round(total_carbon, 2),
            "buildings": building_stats,
            "average_efficiency": round(sum(b["efficiency_score"] for b in building_stats) / len(building_stats), 1)
        }
    
    def conversational_ai_query(self, query):
        """Simple conversational AI for energy queries"""
        query_lower = query.lower()
        
        if "consumption" in query_lower or "usage" in query_lower:
            if "campus" in query_lower or "total" in query_lower:
                overview = self.get_campus_overview()
                return f"Campus-wide energy consumption is predicted at {overview['campus_total_kwh']} kWh today, costing approximately Rs {overview['campus_total_cost_rs']}. This generates {overview['campus_carbon_kg']} kg of CO2."
            else:
                for building in self.buildings.keys():
                    if building.lower() in query_lower:
                        usage = self.generate_current_usage(building)
                        return f"{building} is currently consuming {usage['total_kwh']} kWh with {usage['occupancy_rate']}% occupancy. Efficiency score: {usage['efficiency_score']}/100."
                
                return "Please specify which building you'd like to know about: Main Block, Library, Lab Block, Hostel A, or Cafeteria."
        
        elif "save" in query_lower or "reduce" in query_lower:
            recommendations = self.generate_recommendations("Main Block")
            response = "Here are top energy-saving recommendations:\n"
            for i, rec in enumerate(recommendations[:3], 1):
                response += f"{i}. {rec['suggestion']} (Save {rec['savings_percentage']}%)\n"
            return response
        
        elif "alert" in query_lower or "anomaly" in query_lower or "problem" in query_lower:
            anomalies = self.detect_anomalies()
            if anomalies:
                response = f"Found {len(anomalies)} energy anomalies:\n"
                for anomaly in anomalies[:3]:
                    response += f"- {anomaly['building']}: {anomaly['type']} ({anomaly['severity']} severity)\n"
                return response
            else:
                return "No significant energy anomalies detected. All systems operating normally."
        
        elif "predict" in query_lower or "forecast" in query_lower:
            prediction = self.predict_daily_consumption("Main Block")
            return f"Main Block predicted daily consumption: {prediction['predicted_total_kwh']} kWh, costing Rs {prediction['estimated_cost']}."
        
        elif "carbon" in query_lower or "emission" in query_lower:
            overview = self.get_campus_overview()
            return f"Today's predicted carbon footprint: {overview['campus_carbon_kg']} kg CO2. That's equivalent to driving {round(overview['campus_carbon_kg'] / 0.4, 0)} km in a car."
        
        else:
            return "I can help you with: energy consumption, predictions, savings recommendations, alerts, and carbon emissions. What would you like to know?"


def main():
    print("=" * 60)
    print("     SMART CAMPUS ENERGY MONITOR")
    print("     AI-Powered Sustainability Solution")
    print("=" * 60)
    print()
    
    monitor = SmartCampusEnergyMonitor()
    
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Real-time Energy Dashboard")
        print("2. Daily Consumption Prediction")
        print("3. Detect Anomalies & Alerts")
        print("4. Get Energy Saving Recommendations")
        print("5. Campus Overview")
        print("6. Ask AI Assistant")
        print("7. Exit")
        print()
        
        choice = input("Select an option (1-7): ").strip()
        
        if choice == "1":
            print("\n--- REAL-TIME ENERGY DASHBOARD ---")
            for building in monitor.buildings.keys():
                usage = monitor.generate_current_usage(building)
                print(f"\n{building}:")
                print(f"  Total Consumption: {usage['total_kwh']} kWh")
                print(f"  AC: {usage['ac_kwh']} kWh | Lights: {usage['lights_kwh']} kWh")
                print(f"  Occupancy: {usage['occupancy_rate']}%")
                print(f"  Efficiency Score: {usage['efficiency_score']}/100")
        
        elif choice == "2":
            print("\n--- DAILY CONSUMPTION PREDICTION ---")
            building = input("Enter building name (or 'all'): ").strip()
            
            if building.lower() == "all":
                for b in monitor.buildings.keys():
                    pred = monitor.predict_daily_consumption(b)
                    print(f"\n{b}: {pred['predicted_total_kwh']} kWh (Rs {pred['estimated_cost']})")
            else:
                if building in monitor.buildings:
                    pred = monitor.predict_daily_consumption(building)
                    print(f"\nBuilding: {pred['building']}")
                    print(f"Predicted Total: {pred['predicted_total_kwh']} kWh")
                    print(f"Estimated Cost: Rs {pred['estimated_cost']}")
                    print(f"Carbon Footprint: {pred['carbon_footprint_kg']} kg CO2")
                else:
                    print("Building not found!")
        
        elif choice == "3":
            print("\n--- ANOMALY DETECTION ---")
            anomalies = monitor.detect_anomalies()
            
            if anomalies:
                print(f"Found {len(anomalies)} anomalies:")
                for i, anomaly in enumerate(anomalies, 1):
                    print(f"\n{i}. {anomaly['building']}")
                    print(f"   Issue: {anomaly['type']}")
                    print(f"   Severity: {anomaly['severity']}")
                    print(f"   Recommendation: {anomaly['recommendation']}")
            else:
                print("No anomalies detected. All systems normal.")
        
        elif choice == "4":
            print("\n--- ENERGY SAVING RECOMMENDATIONS ---")
            building = input("Enter building name: ").strip()
            
            if building in monitor.buildings:
                recommendations = monitor.generate_recommendations(building)
                for i, rec in enumerate(recommendations, 1):
                    print(f"\n{i}. {rec['category']}")
                    print(f"   {rec['suggestion']}")
                    print(f"   Potential Savings: {rec['potential_savings_kwh']} kWh ({rec['savings_percentage']}%)")
            else:
                print("Building not found!")
        
        elif choice == "5":
            print("\n--- CAMPUS OVERVIEW ---")
            overview = monitor.get_campus_overview()
            print(f"Total Campus Consumption: {overview['campus_total_kwh']} kWh")
            print(f"Total Cost: Rs {overview['campus_total_cost_rs']}")
            print(f"Carbon Footprint: {overview['campus_carbon_kg']} kg CO2")
            print(f"Average Efficiency: {overview['average_efficiency']}/100")
            print("\nBuilding Breakdown:")
            for building in overview['buildings']:
                print(f"  {building['building']}: {building['daily_predicted_kwh']} kWh (Efficiency: {building['efficiency_score']}/100)")
        
        elif choice == "6":
            print("\n--- AI ASSISTANT ---")
            print("Ask me about energy consumption, predictions, savings, alerts, or carbon emissions.")
            print("Type 'back' to return to menu.")
            
            while True:
                query = input("\nYou: ").strip()
                if query.lower() == 'back':
                    break
                
                response = monitor.conversational_ai_query(query)
                print(f"\nAI: {response}")
        
        elif choice == "7":
            print("\nThank you for using Smart Campus Energy Monitor!")
            print("Together, we can build a sustainable future!")
            break
        
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()