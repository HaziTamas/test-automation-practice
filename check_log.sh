#!/bin/bash

FILE="$1"

if [ ! -f "$FILE" ]; then
   echo "File not found: $FILE"
   exit 2
fi

COUNT=$(grep -c "ERROR" "$FILE") 
echo "Errors: $COUNT"

if [ "$COUNT" -gt 0 ]; then
   exit 1
fi

exit 0
