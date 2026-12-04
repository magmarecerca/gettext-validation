#!/bin/sh -l

echo "Checking .po files in $1..."
ERRORS=0

for filename in $(find "$1" -type f -name '*.po')
do
  echo -n "→ $filename..."

  # Check syntax
  msgfmt -o /dev/null "$filename"
  returnValue=$?

  if [ $returnValue -ne 0 ]; then
    echo "contains syntax errors!"
    ERRORS=$((ERRORS + 1))
    continue
  fi

  # Check missing translations
  msgattrib --untranslated "$filename"
  MISSING=$(msgattrib --untranslated "$filename" | grep -c '^msgid ')

  # Check fuzzy translations
  msgattrib --only-fuzzy "$filename"
  FUZZY=$(msgattrib --only-fuzzy "$filename" | grep -c '^msgid ')

  if [ "$MISSING" -gt 0 ] || [ "$FUZZY" -gt 0 ]; then
    echo "contains issues! ($MISSING missing, $FUZZY fuzzy)"
    ERRORS=$((ERRORS + 1))
  else
    echo "ok"
  fi
done

echo ""

if [ "$ERRORS" -gt 0 ]; then
  echo "FOUND $ERRORS ERROR(S) IN THE TRANSLATION FILES. SEE ABOVE FOR DETAILS."
  exit 1
else
  echo "No errors found."
  exit 0
fi
