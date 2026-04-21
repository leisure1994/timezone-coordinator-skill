#!/usr/bin/env python3
"""Timezone Coordinator - Multi-timezone meeting planner."""
from datetime import datetime, timedelta
import sys

class TimezoneCoordinator:
    ZONES = {
        'UTC': 0, 'Beijing': 8, 'Tokyo': 9, 'Sydney': 10,
        'London': 0, 'Paris': 1, 'Berlin': 1, 'Moscow': 3,
        'New_York': -5, 'Chicago': -6, 'Denver': -7, 'LA': -8,
    }
    
    def convert(self, dt_str, from_zone, to_zone):
        from_offset = self.ZONES.get(from_zone, 0)
        to_offset = self.ZONES.get(to_zone, 0)
        dt = datetime.strptime(dt_str, '%Y-%m-%d %H:%M')
        utc = dt - timedelta(hours=from_offset)
        return utc + timedelta(hours=to_offset)
    
    def suggest_slots(self, participants, duration_hours=1):
        """Suggest meeting slots that work for all zones."""
        # Simple: find overlap of business hours (9-17 local)
        slots = []
        for hour in range(0, 24):
            utc = datetime.now().replace(hour=hour, minute=0, second=0)
            valid = True
            for name, zone in participants.items():
                local = utc + timedelta(hours=self.ZONES.get(zone, 0))
                if not (9 <= local.hour < 17):
                    valid = False
                    break
            if valid:
                slots.append(hour)
        return slots

def main():
    if len(sys.argv) > 3:
        dt, fz, tz = sys.argv[1], sys.argv[2], sys.argv[3]
        result = TimezoneCoordinator().convert(dt, fz, tz)
        print(result.strftime('%Y-%m-%d %H:%M'))
    else:
        print("Usage: python timezone_coord.py '2026-04-21 14:00' Beijing New_York")

if __name__ == '__main__': main()
