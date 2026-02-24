import time
import random

def line():
    print("=" * 60)

def stage(name):
    print(f"\n🔹 Stage: {name}")
    for i in range(1, 6):
        print(f"   Running step {i}...")
        time.sleep(0.5)
    print(f"   ✅ {name} Completed!")

def random_test_results():
    total = 10
    passed = random.randint(7, 10)
    failed = total - passed
    return passed, failed

line()
print("🚀  ARCHANA CI/CD PIPELINE DEMO  🚀")
line()

time.sleep(1)

stage("Checkout Code")
stage("Install Dependencies")
stage("Run Tests")

passed, failed = random_test_results()

print("\n📊 Test Summary")
print(f"   ✅ Passed: {passed}")
print(f"   ❌ Failed: {failed}")

if failed == 0:
    print("\n🎉 All tests passed! Deployment starting...")
    stage("Deploy Application")
    print("\n🏆 DEPLOYMENT SUCCESSFUL!")
else:
    print("\n⚠️ Some tests failed. Fix issues before deployment.")

line()
print("✨ Pipeline Finished ✨")
line()
