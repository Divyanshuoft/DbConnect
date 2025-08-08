import sys

from scripts.pg_demo import add_user, list_users
from scripts.mongo_demo import add_message, list_messages
from scripts.cassandra_demo import add_log, list_logs
from scripts.redis_demo import cache_user, get_user
from scripts.influx_demo import add_cpu, list_cpu
from scripts.neo4j_demo import add_friendship, list_friendships

def menu():
    while True:
        print("\n=== DB Lab CLI ===")
        print("1) Add user (Postgres)")
        print("2) List users (Postgres)")
        print("3) Send message (MongoDB)")
        print("4) Show messages (MongoDB)")
        print("5) Add log (Cassandra)")
        print("6) Show logs (Cassandra)")
        print("7) Cache user (Redis)")
        print("8) Get cached user (Redis)")
        print("9) Add CPU metric (InfluxDB)")
        print("10) Show CPU metrics (InfluxDB)")
        print("11) Add friendship (Neo4j)")
        print("12) Show friendships (Neo4j)")
        print("0) Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                add_user(input("Name: "), input("Email: "))
            elif choice == "2":
                list_users()
            elif choice == "3":
                add_message(input("From: "), input("To: "), input("Message: "))
            elif choice == "4":
                list_messages()
            elif choice == "5":
                add_log(input("User ID: "), input("Action: "))
            elif choice == "6":
                list_logs()
            elif choice == "7":
                cache_user(input("User ID: "), input("Name: "))
            elif choice == "8":
                get_user(input("User ID: "))
            elif choice == "9":
                add_cpu(float(input("CPU usage (0-1): ")))
            elif choice == "10":
                list_cpu()
            elif choice == "11":
                add_friendship(input("User A: "), input("User B: "))
            elif choice == "12":
                list_friendships()
            elif choice == "0":
                sys.exit(0)
            else:
                print("❌ Invalid choice")
        except Exception as e:
            print("💥 Error:", e)

if __name__ == "__main__":
    menu()
