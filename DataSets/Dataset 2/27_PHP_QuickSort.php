<?php

class QuickSortAlgo {
    public static function sort(&$arr, $low, $high) {
        if ($low < $high) {
            $pi = self::partition($arr, $low, $high);
            self::sort($arr, $low, $pi - 1);
            self::sort($arr, $pi + 1, $high);
        }
    }

    private static function partition(&$arr, $low, $high) {
        $pivot = $arr[$high];
        $i = ($low - 1);
        for ($j = $low; $j < $high; $j++) {
            if ($arr[$j] < $pivot) {
                $i++;
                $temp = $arr[$i];
                $arr[$i] = $arr[$j];
                $arr[$j] = $temp;
            }
        }
        $temp = $arr[$i + 1];
        $arr[$i + 1] = $arr[$high];
        $arr[$high] = $temp;
        return $i + 1;
    }
}
