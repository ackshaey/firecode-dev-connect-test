// Is Unique (String, Easy)
// https://firecode.io/problems/java/is-unique?ref=gh

import java.util.HashSet;
import java.util.Set;

public class Solution {
  public boolean areAllAsciiCharactersUnique(String str) {
    if (str == null) return true;
    Set<Character> seen = new HashSet<>();
    for (char c : str.toCharArray()) { if (!seen.add(c)) return false; }
    return true;
  }
}
