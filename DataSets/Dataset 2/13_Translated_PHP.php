<?php

class SortingAssignment {
    public static function sort(&$arr, $left, $right) {
        if ($left < $right) {
            $mid = $left + (int)(($right - $left) / 2);
            self::sort($arr, $left, $mid);
            self::sort($arr, $mid + 1, $right);
            self::merge($arr, $left, $mid, $right);
        }
    }

    private static function merge(&$arr, $left, $mid, $right) {
        $n1 = $mid - $left + 1;
        $n2 = $right - $mid;

        $L = array();
        $R = array();

        for ($i = 0; $i < $n1; $i++) $L[$i] = $arr[$left + $i];
        for ($j = 0; $j < $n2; $j++) $R[$j] = $arr[$mid + 1 + $j];

        $i = 0;
        $j = 0;
        $k = $left;
        while ($i < $n1 && $j < $n2) {
            if ($L[$i] <= $R[$j]) {
                $arr[$k] = $L[$i];
                $i++;
            } else {
                $arr[$k] = $R[$j];
                $j++;
            }
            $k++;
        }

        while ($i < $n1) {
            $arr[$k] = $L[$i];
            $i++;
            $k++;
        }
        while ($j < $n2) {
            $arr[$k] = $R[$j];
            $j++;
            $k++;
        }
    }
}
?>
