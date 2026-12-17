set -e
args=(--middle)
for tab in 'Bed map' 'Buy' 'Make' 'Frame' 'Rails' 'Pivot' 'Rear' 'Fit checks';do
 args+=(--print-output "$tab")
 col=G; if [ "$tab" = Buy ];then col=M;elif [ "$tab" = Make ];then col=I;fi
 checks+=(--title "$tab!B2:${col}2" --gutter "$tab!A")
done
"$DP" post.py
"$DP" "$SK/container_tools/set_default_font.py" "$FILE" "${args[@]}"
"$DP" print.py
"$DP" "$SK/container_tools/check_style.py" "$FILE" --middle --print-output Buy --print-support "Bed map" --print-support Make --print-support Frame --print-support Rails --print-support Pivot --print-support Rear --print-support "Fit checks" "${checks[@]}" --neutral-header 'Buy!B8:K8' --neutral-header 'Make!B8:I8' > qa/style.log || cat qa/style.log
"$DP" "$SK/container_tools/check_formulas.py" "$FILE" --direct-link 'Bed map!C6' --direct-link 'Bed map!E6' --direct-link 'Bed map!G6' --direct-link 'Pivot!D33:D40' --direct-link 'Rear!D39:D47' --direct-link 'Rails!D30:D36' --direct-link 'Frame!D44:D48' --business-rule 'Buy!J9:J30' 'Display Price? beside a missing editable unit price.' --business-rule 'Buy!J32:J36' 'Do not display incomplete prices as a full purchase estimate.' > qa/form.log || cat qa/form.log
"$DP" "$SK/container_tools/check_worksheet_order.py" "$FILE"
"$DEPS/bin/override/soffice" -env:UserInstallation=file://"$WS/lo" --headless --convert-to pdf --outdir qa "$FILE"
"$DEPS/bin/override/pdfinfo" "qa/Y120 illustrated bed.pdf" |grep -E 'Pages|Page size'
"$DEPS/bin/override/pdftoppm" -scale-to 700 -png "qa/Y120 illustrated bed.pdf" qa/pr
