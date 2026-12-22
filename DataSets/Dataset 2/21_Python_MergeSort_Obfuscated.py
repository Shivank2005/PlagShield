def process_data(data_list, s_idx, e_idx):
    # This is a highly obfuscated Python Merge Sort 
    # to test same-language semantic/structural obfuscation detection
    if s_idx < e_idx:
        m_idx = s_idx + (e_idx - s_idx) // 2
        process_data(data_list, s_idx, m_idx)
        process_data(data_list, m_idx + 1, e_idx)
        combine_segments(data_list, s_idx, m_idx, e_idx)

def combine_segments(target, s, m, e):
    len1, len2 = m - s + 1, e - m
    left_seg, right_seg = [0] * len1, [0] * len2
    
    idx1 = 0
    while idx1 < len1:
        left_seg[idx1] = target[s + idx1]
        idx1 += 1
        
    idx2 = 0
    while idx2 < len2:
        right_seg[idx2] = target[m + 1 + idx2]
        idx2 += 1
        
    ptr1, ptr2, ptr3 = 0, 0, s
    while ptr1 < len1 and ptr2 < len2:
        if left_seg[ptr1] <= right_seg[ptr2]:
            target[ptr3] = left_seg[ptr1]
            ptr1 += 1
        else:
            target[ptr3] = right_seg[ptr2]
            ptr2 += 1
        ptr3 += 1
        
    while ptr1 < len1:
        target[ptr3] = left_seg[ptr1]
        ptr1 += 1
        ptr3 += 1
        
    while ptr2 < len2:
        target[ptr3] = right_seg[ptr2]
        ptr2 += 1
        ptr3 += 1
