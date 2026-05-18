# literally just an 'if' statement T o T, also this needs to be in register_pet
# between the curly bracket and the queue.append(form_data)

    pid = list(form_data.keys())[0]
    info = form_data[pid]
    is_emergency = info["Condition Severity"].startswith("1")  # ← check severity

    if is_emergency:
        print(f"\n  !!!WARNING!!!: {info['Pet Name']} is an EMERGENCY case and has been moved to the front of the queue!")
        queue.insert(0, form_data)  # ← jumps to front
    else: