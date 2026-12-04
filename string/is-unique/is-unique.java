// Is Unique (String, Easy)
// https://firecode.io/problems/java/is-unique?ref=gh

public class Solution { public boolean areAllAsciiCharactersUnique(String str) { return str.chars().distinct().count() == str.length(); } } // MARKER-KEEP-ME
