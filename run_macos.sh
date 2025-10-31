#!/bin/bash

echo "Running Test..."
echo "======================================"

chmod +x ./Tester/eval_quiz

# Execute the .app bundle directly
./Tester/eval_quiz
# Clean up mock files after running
rm -rf ./Tester/mock_files

echo ""
echo "Test completed!"
