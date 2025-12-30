#!/usr/bin/env python3
import json
import glob
import sys

def aggregate_results(results_dir='results'):
    """Load and aggregate all test results"""
    
    results = []
    for filepath in glob.glob(f"{results_dir}/metrics_*.json"):
        with open(filepath, 'r') as f:
            results.append(json.load(f))
    
    if not results:
        print("No results found!")
        return
    
    successful = [r for r in results if r['success']]
    
    print("\n" + "="*60)
    print("TEST RESULTS SUMMARY")
    print("="*60)
    print(f"Total tests: {len(results)}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(results) - len(successful)}")
    print(f"Success rate: {len(successful)/len(results)*100:.1f}%")
    
    if successful:
        avg_time = sum(r['completion_time'] for r in successful) / len(successful)
        avg_dist = sum(r['distance_traveled'] for r in successful) / len(successful)
        avg_eff = sum(r['path_efficiency'] for r in successful) / len(successful)
        
        print(f"\nAverage completion time: {avg_time:.2f}s")
        print(f"Average distance traveled: {avg_dist:.2f}m")
        print(f"Average path efficiency: {avg_eff:.2%}")
    
    print("="*60 + "\n")
    
    # Save summary
    summary = {
        'total': len(results),
        'successful': len(successful),
        'success_rate': len(successful)/len(results)*100,
        'results': results
    }
    
    with open(f"{results_dir}/summary.json", 'w') as f:
        json.dump(summary, f, indent=2)
    
    print(f"Summary saved to {results_dir}/summary.json")

if __name__ == '__main__':
    results_dir = sys.argv[1] if len(sys.argv) > 1 else 'results'
    aggregate_results(results_dir)