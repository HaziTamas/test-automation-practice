if .venv/bin/pytest; then
    echo "OK"
    echo $?
else
    echo "TESTS FAILED"
    exit 1
fi
